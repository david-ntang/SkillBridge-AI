

from flask import Flask, render_template, request, jsonify, send_file

from database import initialize_database, get_db_connection

from question_bank.python_questions import (
    PYTHON_QUESTION_BANK,
    get_questions,
    get_general_assessment,
    get_question_counts
)



from docx import Document

from docx.shared import Inches, Pt

from reportlab.lib.pagesizes import A4

from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

from reportlab.lib import colors

from reportlab.lib.units import inch

from reportlab.platypus import (

    SimpleDocTemplate, Paragraph, Spacer, HRFlowable

)



import io
import re
import os
import json

from urllib.parse import urlparse

from xml.sax.saxutils import escape

from ollama import Client


from dotenv import load_dotenv
from google import genai

load_dotenv()






OLLAMA_HOST = os.environ.get(

    "OLLAMA_HOST", "http://127.0.0.1:11434"
)

OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:3b")



ollama_client = Client(host=OLLAMA_HOST)



app = Flask(__name__)

initialize_database()





@app.route("/")

def home():

    return render_template("index.html")





# =========================================================

# LEARNING GOALS

# =========================================================



@app.route("/api/goals", methods=["GET"])

def get_goals():

    connection = get_db_connection()

    try:

        rows = connection.execute("""

            SELECT id, title, description, completed

            FROM learning_goals

            ORDER BY id DESC

        """).fetchall()



        return jsonify([

            {

                "id": row["id"],

                "title": row["title"],

                "description": row["description"],

                "completed": bool(row["completed"]),

            }

            for row in rows

        ])

    finally:

        connection.close()





@app.route("/api/goals", methods=["POST"])

def create_goal():

    data = request.get_json(silent=True) or {}

    title = data.get("title", "")

    description = data.get("description", "")



    if not isinstance(title, str) or not title.strip():

        return jsonify({"error": "Goal title is required."}), 400



    if not isinstance(description, str):

        return jsonify({"error": "Description must be text."}), 400



    title = title.strip()

    description = description.strip()



    connection = get_db_connection()

    try:

        cursor = connection.execute("""

            INSERT INTO learning_goals (title, description)

            VALUES (?, ?)

        """, (title, description))

        connection.commit()



        return jsonify({

            "message": "Learning goal saved successfully.",

            "id": cursor.lastrowid,

            "title": title,

            "description": description,

            "completed": False,

        }), 201

    finally:

        connection.close()





@app.route("/api/goals/<int:goal_id>", methods=["PUT"])

def update_goal(goal_id):

    data = request.get_json(silent=True) or {}

    title = data.get("title")

    description = data.get("description")



    if title is not None and (

        not isinstance(title, str) or not title.strip()

    ):

        return jsonify({"error": "Goal title cannot be empty."}), 400



    if description is not None and not isinstance(description, str):

        return jsonify({"error": "Description must be text."}), 400



    connection = get_db_connection()

    try:

        existing = connection.execute("""

            SELECT id, title, description, completed

            FROM learning_goals

            WHERE id = ?

        """, (goal_id,)).fetchone()



        if existing is None:

            return jsonify({"error": "Learning goal not found."}), 404



        new_title = (

            title.strip() if title is not None else existing["title"]

        )

        new_description = (

            description.strip()

            if description is not None

            else existing["description"]

        )



        connection.execute("""

            UPDATE learning_goals

            SET title = ?, description = ?

            WHERE id = ?

        """, (new_title, new_description, goal_id))

        connection.commit()



        return jsonify({

            "message": "Learning goal updated successfully.",

            "id": goal_id,

            "title": new_title,

            "description": new_description,

            "completed": bool(existing["completed"]),

        })

    finally:

        connection.close()





@app.route("/api/goals/<int:goal_id>", methods=["PATCH"])

def update_goal_completion(goal_id):

    data = request.get_json(silent=True) or {}

    completed = data.get("completed")



    if not isinstance(completed, bool):

        return jsonify({

            "error": "Completed must be true or false."

        }), 400



    connection = get_db_connection()

    try:

        cursor = connection.execute("""

            UPDATE learning_goals

            SET completed = ?

            WHERE id = ?

        """, (int(completed), goal_id))



        if cursor.rowcount == 0:

            return jsonify({"error": "Learning goal not found."}), 404



        connection.commit()

        return jsonify({

            "message": "Learning goal completion updated successfully.",

            "id": goal_id,

            "completed": completed,

        })

    finally:

        connection.close()





@app.route("/api/goals/<int:goal_id>", methods=["DELETE"])

def delete_goal(goal_id):

    connection = get_db_connection()

    try:

        cursor = connection.execute(

            "DELETE FROM learning_goals WHERE id = ?", (goal_id,)

        )



        if cursor.rowcount == 0:

            return jsonify({"error": "Learning goal not found."}), 404



        connection.commit()

        return jsonify({

            "message": "Learning goal deleted successfully."

        })

    finally:

        connection.close()





# =========================================================

# STUDY NOTES

# =========================================================



@app.route("/api/notes", methods=["GET"])

def get_notes():

    connection = get_db_connection()

    try:

        rows = connection.execute("""

            SELECT id, title, content, created_at

            FROM notes

            ORDER BY id DESC

        """).fetchall()



        return jsonify([

            {

                "id": row["id"],

                "title": row["title"],

                "content": row["content"],

                "created_at": row["created_at"],

            }

            for row in rows

        ])

    finally:

        connection.close()





@app.route("/api/notes", methods=["POST"])

def create_note():

    data = request.get_json(silent=True) or {}

    title = data.get("title", "")

    content = data.get("content", "")



    if not isinstance(title, str) or not title.strip():

        return jsonify({"error": "Note title is required."}), 400



    if not isinstance(content, str):

        return jsonify({"error": "Note content must be text."}), 400



    title = title.strip()

    content = content.strip()



    connection = get_db_connection()

    try:

        cursor = connection.execute("""

            INSERT INTO notes (title, content)

            VALUES (?, ?)

        """, (title, content))

        connection.commit()



        return jsonify({

            "message": "Study note saved successfully.",

            "id": cursor.lastrowid,

            "title": title,

            "content": content,

        }), 201

    finally:

        connection.close()





@app.route("/api/notes/<int:note_id>", methods=["PUT"])

def update_note(note_id):

    data = request.get_json(silent=True) or {}

    title = data.get("title")

    content = data.get("content")



    if not isinstance(title, str) or not title.strip():

        return jsonify({"error": "Note title is required."}), 400



    if not isinstance(content, str) or not content.strip():

        return jsonify({"error": "Note content is required."}), 400



    connection = get_db_connection()

    try:

        cursor = connection.execute("""

            UPDATE notes

            SET title = ?, content = ?

            WHERE id = ?

        """, (title.strip(), content.strip(), note_id))



        if cursor.rowcount == 0:

            return jsonify({"error": "Study note not found."}), 404



        connection.commit()

        return jsonify({

            "message": "Study note updated successfully.",

            "id": note_id,

            "title": title.strip(),

            "content": content.strip(),

        })

    finally:

        connection.close()





@app.route("/api/notes/<int:note_id>", methods=["DELETE"])

def delete_note(note_id):

    connection = get_db_connection()

    try:

        cursor = connection.execute(

            "DELETE FROM notes WHERE id = ?", (note_id,)

        )



        if cursor.rowcount == 0:

            return jsonify({"error": "Study note not found."}), 404



        connection.commit()

        return jsonify({"message": "Study note deleted successfully."})

    finally:

        connection.close()





@app.route("/api/notes", methods=["DELETE"])

def delete_all_notes():

    connection = get_db_connection()

    try:

        connection.execute("DELETE FROM notes")

        connection.commit()

        return jsonify({

            "message": "All study notes deleted successfully."

        })

    finally:

        connection.close()





# =========================================================

# LEARNING RESOURCES

# =========================================================



@app.route("/api/resources", methods=["GET"])

def get_resources():

    connection = get_db_connection()

    try:

        rows = connection.execute("""

            SELECT id, title, url, description, created_at

            FROM resources

            ORDER BY id DESC

        """).fetchall()



        return jsonify([

            {

                "id": row["id"],

                "title": row["title"],

                "url": row["url"],

                "description": row["description"],

                "created_at": row["created_at"],

            }

            for row in rows

        ])

    finally:

        connection.close()





@app.route("/api/resources", methods=["POST"])

def create_resource():

    data = request.get_json(silent=True) or {}

    title = data.get("title", "")

    url = data.get("url", "")

    description = data.get("description", "")



    if not isinstance(title, str) or not title.strip():

        return jsonify({"error": "Resource title is required."}), 400



    if not isinstance(url, str) or not url.strip():

        return jsonify({"error": "Resource URL is required."}), 400



    if not isinstance(description, str):

        return jsonify({

            "error": "Resource description must be text."

        }), 400



    title = title.strip()

    url = url.strip()

    description = description.strip()



    parsed_url = urlparse(url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:

        return jsonify({

            "error": "Enter a valid HTTP or HTTPS resource URL."

        }), 400



    connection = get_db_connection()

    try:

        cursor = connection.execute("""

            INSERT INTO resources (title, url, description)

            VALUES (?, ?, ?)

        """, (title, url, description))

        connection.commit()



        return jsonify({

            "message": "Learning resource saved successfully.",

            "id": cursor.lastrowid,

            "title": title,

            "url": url,

            "description": description,

        }), 201

    finally:

        connection.close()





@app.route("/api/resources/<int:resource_id>", methods=["DELETE"])

def delete_resource(resource_id):

    connection = get_db_connection()

    try:

        cursor = connection.execute(

            "DELETE FROM resources WHERE id = ?", (resource_id,)

        )



        if cursor.rowcount == 0:

            return jsonify({"error": "Learning resource not found."}), 404



        connection.commit()

        return jsonify({

            "message": "Learning resource deleted successfully."

        })

    finally:

        connection.close()





# =========================================================

# LEARNING ASSISTANT

# =========================================================



@app.route("/api/assistant", methods=["POST"])

def learning_assistant():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "")

    previous_question = data.get("previousQuestion", "")



    if not isinstance(question, str) or not question.strip():

        return jsonify({"error": "Please enter a question."}), 400



    if not isinstance(previous_question, str):

        previous_question = ""

        
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    if not api_key:
        return jsonify({
            "error": "Gemini API key is missing. Please check your .env file."
        }), 500

    try:
        gemini_client = genai.Client(api_key=api_key)

        prompt = f"""
You are SkillBridge AI, a friendly learning assistant.

Your job is to help students and beginners understand technology,
programming, data engineering, and career development.

Instructions:
- Explain things in simple beginner-friendly English.
- Break difficult topics into small steps.
- Use everyday examples where helpful.
- Explain code line by line when asked.
- Give practical examples and exercises.
- Be patient and encouraging.
- Answer the actual question instead of asking the learner
  to specify a topic they have already mentioned.

Previous question: {previous_question}

Current question: {question}

Give a clear and helpful answer.
"""

        response = gemini_client.models.generate_content(
            model=model,
            contents=prompt
        )

        answer = response.text

        if not answer:
            answer = "Sorry, I could not generate an answer. Please try again."

        return jsonify({
            "answer": answer,
            "mode": "gemini"
        })

    except Exception as e:
        app.logger.exception("Gemini Learning Assistant error")
        return jsonify({
            "error": "The AI assistant could not respond. Please try again."
        }), 502




    def get_topic(text):

        topics = [

            ("Python", r"\bpython\b"),

            ("JavaScript", r"\bjavascript\b|\bjava script\b"),

            ("HTML", r"\bhtml\b"),

            ("CSS", r"\bcss\b|\bcascading style sheets\b"),

            ("Flask", r"\bflask\b"),

            ("SQL", r"\bsql\b|\bsqlite\b|\bdatabase\b|\bdatabases\b"),

        ]



        for name, pattern in topics:

            if re.search(pattern, text, re.IGNORECASE):

                return name



        return "programming"



  
    def answer_question(text, context=""):
        q = text.lower().strip()
        topic = get_topic(text)

        follow_up_phrases = [
            "give me another example",
            "another example",
            "explain it",
            "explain more",
            "tell me more",
            "make it simpler",
            "explain it simply",
            "give me an example",
            "give me exercises",
            "give me a quiz",
            "quiz me",
            "give me practice questions",
            "continue",
        ]

       
        is_follow_up = any(
            phrase in q for phrase in follow_up_phrases
        )

        if topic == "programming" and is_follow_up:
            topic = get_topic(context)

        # Follow-up examples.
        if is_follow_up:
            if "variable" in context.lower():
                return (
                    "ANOTHER VARIABLE EXAMPLE\n\n"
                    "score = 85\n"
                    "print(score)\n\n"
                    "The variable score stores 85. "
                    "print(score) displays it."
                )


        # Follow-up examples.
        if is_follow_up:
            if "variable" in context.lower():
                return (
                    "ANOTHER VARIABLE EXAMPLE\n\n"
                    "score = 85\n"
                    "print(score)\n\n"
                    "The variable score stores 85. "
                    "print(score) displays it."
                )

            if re.search(
                r"\b(loop|loops|iteration)\b", context.lower()
            ):
                return (
                    "ANOTHER LOOP EXAMPLE\n\n"
                    "for number in range(1, 4):\n"
                    "    print(number * 2)\n\n"
                    "Output:\n2\n4\n6\n\n"
                    "The loop multiplies each number by 2."
                )

            return (
                f"Let's continue with {topic}.\n\n"
                "Please specify the concept you want to explore, "
                "or ask for an example or practice exercise."
            )

        # Python answers.


        if topic == "Python":

            if "data type" in q or "data types" in q:

                return (

                    "PYTHON DATA TYPES\n\n"

                    "A data type describes the kind of value stored.\n\n"

                    "name = 'David'       # string (str)\n"

                    "age = 23             # integer (int)\n"

                    "height = 1.75        # float\n"

                    "is_student = True    # boolean (bool)\n\n"

                    "Strings store text, integers store whole numbers, "

                    "floats store decimal numbers, and booleans store "

                    "True or False."

                )





            if "variable" in q:

                return (

                    "PYTHON VARIABLES\n\n"

                    "A variable is like a labelled container "

                    "that stores a value.\n\n"

                    "EXAMPLE 1: STORING A NAME\n\n"

                    "name = 'David'\n"

                    "print(name)\n\n"

                    "Output:\nDavid\n\n"

                    "Explanation: The variable name stores the text "

                    "'David'. print(name) displays that text.\n\n"

                    "EXAMPLE 2: STORING AN AGE\n\n"

                    "age = 23\n"

                    "print(age)\n\n"

                    "Output:\n23\n\n"

                    "Explanation: The variable age stores the number "

                    "23. print(age) displays that number.\n\n"

                    "Remember: A variable is a name used to store "

                    "a value that your program can use later."

                )





            # Check combined function-and-loop questions first.

            if "function" in q and re.search(

                r"\b(loop|loops|for|while)\b", q

            ):

                return (

                    "PYTHON FUNCTIONS AND LOOPS\n\n"

                    "A function is a reusable block of code. "

                    "A loop repeats instructions. You can place a loop "

                    "inside a function and run it by calling the function.\n\n"

                    "Example:\n"

                    "def count_numbers():\n"

                    "    for number in range(1, 4):\n"

                    "        print(number)\n\n"

                    "count_numbers()\n\n"

                    "Output:\n1\n2\n3\n\n"

                    "Explanation:\n"

                    "1. def count_numbers(): defines the function.\n"

                    "2. The for loop repeats for 1, 2, and 3.\n"

                    "3. print(number) displays each number.\n"

                    "4. count_numbers() calls the function."

                )



            if re.search(r"\b(for loop|while loop|loops?)\b", q):

                return (

                    "PYTHON LOOPS\n\n"

                    "A loop repeats instructions.\n\n"

                    "for number in range(1, 4):\n"

                    "    print(number)\n\n"

                    "Output:\n1\n2\n3\n\n"

                    "range(1, 4) produces 1, 2, and 3. "

                    "The loop runs once for each number."

                )



            if "function" in q:

                return (

                    "PYTHON FUNCTIONS\n\n"

                    "A function is a reusable block of code.\n\n"

                    "def greet():\n"

                    "    print('Hello, world!')\n\n"

                    "greet()\n\n"

                    "Output:\nHello, world!\n\n"

                    "The def keyword defines the function. "

                    "Calling greet() runs its code."

                )



            if (

                re.search(r"\blists?\b", q)

                and re.search(

                    r"\bdictionaries\b|\bdictionary\b|\bdicts?\b", q

                )

                and any(word in q for word in [

                    "difference", "compare", "versus", " vs "

                ])

            ):

                return (

                    "PYTHON LISTS VS DICTIONARIES\n\n"

                    "A list stores multiple items in an ordered sequence. "

                    "You access items using an index starting at 0.\n\n"

                    "fruits = ['apple', 'mango', 'orange']\n"

                    "print(fruits[0])\n\n"

                    "Output:\napple\n\n"

                    "A dictionary stores key-value pairs.\n\n"

                    "student = {'name': 'David', 'age': 23}\n"

                    "print(student['name'])\n\n"

                    "Output:\nDavid\n\n"

                    "MAIN DIFFERENCES\n\n"

                    "1. Lists use indexes; dictionaries use keys.\n"

                    "2. Lists store ordered items.\n"

                    "3. Dictionaries store key-value pairs.\n"

                    "4. Both can store multiple items and can be changed."

                )



            if re.search(r"\blists?\b", q):

                return (

                    "PYTHON LISTS\n\n"

                    "A list stores multiple items in one variable.\n\n"

                    "fruits = ['apple', 'mango', 'orange']\n"

                    "print(fruits[0])\n\n"

                    "Output:\napple\n\n"

                    "Python indexes start at 0, so fruits[0] is the first item."

                )



            if re.search(

                r"\bdictionaries\b|\bdictionary\b|\bdicts?\b", q

            ):

                return (

                    "PYTHON DICTIONARIES\n\n"

                    "A dictionary stores key-value pairs.\n\n"

                    "student = {'name': 'David', 'age': 23}\n"

                    "print(student['name'])\n"

                    "print(student['age'])\n\n"

                    "Keys such as 'name' and 'age' access their values."

                )



            if re.search(r"\binput\b|\bprint\b|\boutput\b", q):

                return (

                    "PYTHON INPUT AND OUTPUT\n\n"

                    "print() displays information. input() receives text.\n\n"

                    "name = input('Enter your name: ')\n"

                    "print('Hello, ' + name)\n\n"

                    "The program asks for a name and displays a greeting."

                )



            if "condition" in q or re.search(r"\bif\b|\belif\b|\belse\b", q):

                return (

                    "PYTHON CONDITIONS\n\n"

                    "Conditions let a program make decisions.\n\n"

                    "age = 18\n"

                    "if age >= 18:\n"

                    "    print('Adult')\n"

                    "else:\n"

                    "    print('Not an adult')\n\n"

                    "Python runs the first block when the condition is true; "

                    "otherwise, it runs the else block."

                )



            if (

                "roadmap" in q

                or "learn first" in q

                or "start learning" in q

                or "where do i start" in q

                or (

                    "basics" in q

                    and "variable" not in q

                )

                or (

                    "beginner" in q

                    and "variable" not in q

                )

            ):

                return (

                    "PYTHON BEGINNER ROADMAP\n\n"

                    "1. Variables and data types.\n"

                    "2. Input and output.\n"

                    "3. Conditions: if, elif, and else.\n"

                    "4. Loops: for and while.\n"

                    "5. Lists and dictionaries.\n"

                    "6. Functions.\n"

                    "7. Files and error handling.\n"

                    "8. Small projects, such as a calculator or quiz."

                )



            return (

                "WHAT IS PYTHON?\n\n"

                "Python is a general-purpose programming language known "

                "for readable syntax. It is used in web development, "

                "automation, data analysis, and artificial intelligence.\n\n"

                "Example:\nprint('Hello, world!')\n\n"

                "This displays Hello, world! in the output."

            )



        # HTML answers.



        # Compare HTML and CSS before handling either topic separately.

        asks_html_css_comparison = (

                        re.search(r"\bhtml\b", q)

            and "css" in q

            and any(word in q for word in [

                "difference", "compare", "versus", "vs", "each"

            ])

        )



        if asks_html_css_comparison:

            return (

                "HTML VS CSS\n\n"

                "1. HTML — STRUCTURE\n\n"

                "HTML stands for HyperText Markup Language. "

                "It defines webpage content, such as headings and paragraphs.\n\n"

                "Example:\n"

                "<h1>My First Page</h1>\n"

                "<p>Hello, world!</p>\n\n"

                "2. CSS — STYLING\n\n"

                "CSS stands for Cascading Style Sheets. "

                "It controls the appearance of webpage content, "

                "including colors, fonts, spacing, and layout.\n\n"

                "Example:\n"

                "h1 {\n"

                "    color: blue;\n"

                "    font-size: 32px;\n"

                "}\n\n"

                "MAIN DIFFERENCE\n\n"

                "HTML provides the structure and content of a webpage. "

                "CSS controls how that content looks.\n\n"

                "HTML and CSS work together to create webpages."

            )







        if topic == "HTML":



            if re.search(r"\b(forms?|submit)\b", q):

                return (

                    "HTML FORMS\n\n"

                    "Forms collect information from users.\n\n"

                    '<form>\n'

                    '  <label for="name">Your name:</label>\n'

                    '  <input id="name" name="name" type="text">\n'

                    '  <button type="submit">Submit</button>\n'

                    '</form>\n\n'

                    "A backend or JavaScript can validate and process "

                    "submitted information."

                )



            if "link" in q or "hyperlink" in q:

                return (

                    "HTML LINKS\n\n"

                    "The <a> element creates a link.\n\n"

                    '<a href="https://example.com">Visit this website</a>\n\n'

                    "The href attribute specifies the destination."

                )



            return (

                "WHAT IS HTML?\n\n"

                "HTML stands for HyperText Markup Language. It structures "

                "webpage content using headings, paragraphs, images, links, "

                "and forms.\n\n"

                "Example:\n<h1>My First Page</h1>\n"

                "<p>Hello, world!</p>\n\n"

                "HTML structures content, CSS styles it, and JavaScript "

                "adds interactivity."

            )



        # CSS answers.

        if topic == "CSS":

            if "flexbox" in q or "flex box" in q:

                return (

                    "CSS FLEXBOX\n\n"

                    "Flexbox helps arrange items in a row or column.\n\n"

                    ".container {\n"

                    "    display: flex;\n"

                    "    justify-content: center;\n"

                    "    align-items: center;\n"

                    "}\n\n"

                    "display: flex enables Flexbox. justify-content aligns "

                    "items along the main axis, while align-items aligns "

                    "them along the cross axis."

                )



            if "selector" in q:

                return (

                    "CSS SELECTORS\n\n"

                    "Selectors choose which HTML elements to style.\n\n"

                    "p {\n    color: blue;\n}\n\n"

                    "This styles paragraph elements blue.\n\n"

                    ".card {\n    padding: 16px;\n}\n\n"

                    "A dot selects elements with the class card."

                )



            return (

                "WHAT IS CSS?\n\n"

                "CSS stands for Cascading Style Sheets. It controls "

                "webpage appearance, including colors, fonts, spacing, "

                "and layout.\n\n"

                "Example:\nh1 {\n    color: blue;\n    font-size: 32px;\n}\n\n"

                "Try changing the color or font size."

            )



        # JavaScript answers.

        if topic == "JavaScript":

            if "variable" in q:

                return (

                    "JAVASCRIPT VARIABLES\n\n"

                    "Variables store information.\n\n"

                    "let name = 'David';\nconst age = 23;\n\n"

                    "Use let when you need to reassign a variable. "

                    "Use const when you do not intend to reassign it."

                )



            if re.search(r"\b(loop|loops|iteration)\b", q):

                return (

                    "JAVASCRIPT LOOPS\n\n"

                    "for (let i = 1; i <= 5; i++) {\n"

                    "    console.log(i);\n"

                    "}\n\n"

                    "This prints the numbers 1 through 5."

                )



            if "function" in q:

                return (

                    "JAVASCRIPT FUNCTIONS\n\n"

                    "function greet(name) {\n"

                    "    return 'Hello, ' + name;\n"

                    "}\n\n"

                    "console.log(greet('David'));\n\n"

                    "This function returns a greeting."

                )



            return (

                "WHAT IS JAVASCRIPT?\n\n"

                "JavaScript makes webpages interactive. It can respond "

                "to button clicks, validate forms, and update page content.\n\n"

                "Example:\nconsole.log('Hello, world!');"

            )



        # Flask answers.

        if topic == "Flask":

            if "route" in q or "endpoint" in q:

                return (

                    "FLASK ROUTES\n\n"

                    "A route connects a URL to a Python function.\n\n"

                    "@app.route('/')\n"

                    "def home():\n"

                    "    return 'Welcome to my website!'\n\n"

                    "When someone visits the home URL, Flask runs the "

                    "home function and returns its response."

                )



            return (

                "WHAT IS FLASK?\n\n"

                "Flask is a lightweight Python web framework used to build "

                "web applications and APIs. It supports routes, HTML "

                "templates, HTTP requests, and database integration."

            )



        # SQL and database answers.

        if topic == "SQL":

            if "select" in q or "retrieve" in q or "fetch" in q:

                return (

                    "SQL SELECT\n\n"

                    "SELECT retrieves data from a database table.\n\n"

                    "SELECT name, age FROM students;\n\n"

                    "This retrieves the name and age columns from "

                    "the students table."

                )



            if "insert" in q or "add data" in q:

                return (

                    "SQL INSERT\n\n"

                    "INSERT adds a new record to a table.\n\n"

                    "INSERT INTO students (name, age)\n"

                    "VALUES ('David', 23);\n\n"

                    "This adds a student record."

                )



            return (

                "DATABASES AND SQL\n\n"

                "A database stores and organizes information. SQLite is "

                "a lightweight database. SQL is used to work with relational "

                "databases.\n\n"

                "SELECT — retrieve data.\n"

                "INSERT — add data.\n"

                "UPDATE — change data.\n"

                "DELETE — remove data.\n\n"

                "Use parameterized queries with user input to help "

                "prevent SQL injection."

            )



        if any(phrase in q for phrase in [

            "study plan", "study schedule", "how do i study",

            "manage my time", "procrastination",

        ]):

            return (

                "STUDY PLANNING\n\n"

                "1. Set one clear learning goal.\n"

                "2. Study without distractions for 25 minutes.\n"

                "3. Take a short break.\n"

                "4. Complete a practical exercise.\n"

                "5. Summarize what you learned in Study Notes.\n"

                "6. Review your progress at the end of the day."

            )



        return (

            "I don't have a prepared answer for that exact question yet.\n\n"

            "Try asking about Python variables, data types, loops, "

            "functions, conditions, lists, HTML forms, CSS Flexbox, "

            "JavaScript, Flask routes, SQL, or study planning."

        )



    # Split numbered questions without accidentally splitting on newlines.

    questions = re.split(

        r"(?m)^[ **\t**]*\d+[.)][ **\t**]+",

        question.strip()

    )

    questions = [item.strip() for item in questions if item.strip()]



    if len(questions) <= 1:

        questions = [question.strip()]



    responses = []

    for index, item in enumerate(questions, start=1):

        answer = answer_question(item, previous_question)

        if len(questions) > 1:

            responses.append(f"QUESTION {index}\n\n{answer}")

        else:

            responses.append(answer)



    return jsonify({

        "answer": "\n\n--------------------\n\n".join(responses),

        "mode": "prepared_response",

    })





# =========================================================

# OLLAMA CONNECTION TEST

# =========================================================



@app.route("/api/ollama-test", methods=["GET"])

def ollama_test():

    try:

        response = ollama_client.chat(

            model=OLLAMA_MODEL,

            messages=[{

                "role": "user",

                "content": "Reply with exactly: SkillBridge AI is connected.",

            }],

            stream=False,

        )



        return jsonify({

            "success": True,

            "answer": response["message"]["content"],

        })

    except Exception as error:

        app.logger.exception("Ollama connection test failed")

        return jsonify({

            "success": False,

            "error": str(error),

        }), 500





# =========================================================

# CAREER ASSISTANT

# =========================================================



@app.route("/api/career-assistant", methods=["POST"])

def career_assistant():

    data = request.get_json(silent=True) or {}

    task = data.get("task", "")

    details = data.get("details", "")



    allowed_tasks = {

        "cv": "Create a professional CV or resume",

        "cover_letter": "Write a tailored cover letter",

        "interview": "Prepare interview questions and sample answers",

        "application_email": "Write a professional job application email",

        "skills": "Recommend relevant career skills and a learning plan",

    }



    if task not in allowed_tasks:

        return jsonify({

            "success": False,

            "error": "Please select a valid career assistance service.",

        }), 400



    if not isinstance(details, str):

        return jsonify({

            "success": False,

            "error": "Please enter your career details as text.",

        }), 400



    details = details.strip()



    if not details:

        return jsonify({

            "success": False,

            "error": "Please enter some details before continuing.",

        }), 400



    if len(details) > 8000:

        return jsonify({

            "success": False,

            "error": "Your details are too long. Keep them under 8,000 characters.",

        }), 400



    system_prompt = """

You are SkillBridge AI, a helpful career development assistant.



Give practical, clear, professional, well-organized answers.

Use headings and bullet points where appropriate.



Never invent a user's qualifications, work experience, education,

achievements, certificates, or personal information.



If important information is missing, use clear placeholders or explain

what information the user should provide.

"""



    user_prompt = f"""

The user selected exactly ONE career service: {allowed_tasks[task]}.



USER DETAILS:

{details}



GENERAL RULES:

- Complete only the selected service.

- Never generate additional career services.

- Never invent education, employment, projects, achievements,

  qualifications, or certifications.

- If information is missing, use placeholders or explain what is missing.

- Do not claim the user has experience they did not report.

- Use normal Markdown formatting.

- Return only the requested result.



TASK-SPECIFIC REQUIREMENTS:

"""



    task_instructions = {

        "cv": """

Create ONLY a professional CV using the information supplied.



Use exactly these headings:

Professional Profile

Skills

Education

Work Experience

Projects and Certifications



Never invent skills, qualifications, education, experience, projects,

certifications, achievements, or personal details.

Include only skills the user explicitly confirms.

If the user is learning Python, write "Learning Python".

Use "Familiar with basic computer operations" instead of "Proficient"

unless proficiency is explicitly confirmed.

Use [Add your contact details] if contact details are missing.

For missing education details, use [Add your education details].

If the user confirms no formal work experience, write

"No formal work experience yet."

If no projects or certifications are provided, write

"No projects or certifications provided."

Keep the CV concise. Do not add an Additional Notes section or conclusion.

Do not include a cover letter, email, interview questions, or extra advice.

Return only the CV in Markdown.

""",

        "cover_letter": """

Write ONLY a concise, professional cover letter using facts explicitly

supplied by the user.



Begin with: Dear Hiring Manager,

Write two short body paragraphs.

Use the job title only if the user supplied it.

Never invent an employer, school, course, qualification, skill, project,

experience, achievement, company detail, contact detail, or date.

Describe basic computer operations accurately; do not imply advanced

IT skills.

Thank the employer for considering the application.

End with: Yours faithfully,

Do not add a name placeholder.

Do not include a CV, interview questions, or application email.

Return only the cover letter in Markdown.

""",

        "interview": """

Provide ONLY interview practice questions and sample answers relevant

to the target role and the user's actual background.

Do not include a CV, cover letter, or application email.

""",

        "application_email": """

Write ONLY a job application email with a subject line and email body.

Do not include a CV, cover letter, or interview questions.

""",

        "skills": """

Provide ONLY relevant skills recommendations and a practical learning

plan based on the user's current skills and goals.

Do not include a CV, cover letter, or application email.

""",

    }



    user_prompt += task_instructions[task]



    try:

        response = ollama_client.chat(

            model=OLLAMA_MODEL,

            messages=[

                {"role": "system", "content": system_prompt},

                {"role": "user", "content": user_prompt},

            ],

            stream=False,

            options={"temperature": 0.4},

        )



        answer = response["message"]["content"].strip()



        if not answer:

            return jsonify({

                "success": False,

                "error": "The AI returned an empty answer. Please try again.",

            }), 502



        if task == "cover_letter":

            unwanted_placeholders = [

                r"**\\[**&#x59;our Nam&#x65;**\\]**",

                r"**\\[**&#x59;our Company Nam&#x65;**\\]**",

                r"**\\[**&#x43;ompany Nam&#x65;**\\]**",

                r"**\\[**&#x59;our Addres&#x73;**\\]**",

                r"**\\[**&#x43;ity,?\s*Postcod&#x65;**\\]**",

                r"**\\[**&#x43;ity, State, ZIP Cod&#x65;**\\]**",

                r"**\\[**&#x43;ountr&#x79;**\\]**",

                r"**\\[**&#x45;mail Addres&#x73;**\\]**",

                r"**\\[**&#x59;our Email Addres&#x73;**\\]**",

                r"**\\[**&#x50;hone Numbe&#x72;**\\]**",

                r"**\\[**&#x59;our Phone Numbe&#x72;**\\]**",

                r"**\\[**&#x59;our Contact Informatio&#x6E;**\\]**",

                r"**\\[**&#x44;at&#x65;**\\]**",

            ]



            for pattern in unwanted_placeholders:

                answer = re.sub(

                    pattern, "", answer, flags=re.IGNORECASE

                )



            answer = re.sub(

                r",?\s*which I believe qualifies me for this role",

                "", answer, flags=re.IGNORECASE

            )

            answer = re.sub(

                r"**\n**[ **\t**]***\n**(?:[ **\t**]***\n**)+", "\n\n", answer

            ).strip()



        return jsonify({

            "success": True,

            "task": task,

            "answer": answer,

        })



    except Exception as error:

        app.logger.exception("Career Assistant generation failed")

        return jsonify({

            "success": False,

            "error": str(error),

        }), 500





# =========================================================

# CAREER DOCUMENT DOWNLOADS: WORD AND PDF

# =========================================================



def get_career_document_data():

    data = request.get_json(silent=True) or {}

    answer = data.get("answer", "")

    task = data.get("task", "career_document")



    allowed_tasks = {

        "cv": "CV_Resume",

        "cover_letter": "Cover_Letter",

        "interview": "Interview_Practice",

        "application_email": "Job_Application_Email",

        "skills": "Skills_and_Experience_Guidance",

    }



    if not isinstance(answer, str) or not answer.strip():

        return None, None, (

            jsonify({"error": "Please generate a document first."}), 400

        )



    if len(answer) > 50000:

        return None, None, (

            jsonify({"error": "The document is too long to download."}), 400

        )



    return answer.strip(), allowed_tasks.get(task, "Career_Document"), None





def clean_markdown_line(line):

    line = re.sub(r"!**\\[**([^**\\]**]*)**\\]\\(**[^)]+**\\)**", r"\1", line)

    line = re.sub(r"**\\[**([^**\\]**]+)**\\]\\(**[^)]+**\\)**", r"\1", line)

    line = re.sub(r"**\\*\\***(.*?)**\\*\\***", r"\1", line)

    line = re.sub(r"__(.*?)__", r"\1", line)

    line = re.sub(r"(?<!**\\***)**\\***([^*]+)**\\***(?!**\\***)", r"\1", line)

    line = re.sub(r"\`([^\`]+)\`", r"\1", line)

    return line.strip()





def add_markdown_to_word(document, answer):

    from docx.shared import RGBColor

    from docx.enum.text import WD_ALIGN_PARAGRAPH



    for line in answer.splitlines():

        stripped = line.strip()



        if not stripped or stripped in ("---", "***", "___"):

            continue



        heading_match = re.match(r"^(#{1,3})\s+(.+)$", stripped)



        if heading_match:

            level = len(heading_match.group(1))

            heading_text = clean_markdown_line(heading_match.group(2))



            if level == 1:

                paragraph = document.add_paragraph()

                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

                run = paragraph.add_run(heading_text)

                run.bold = True

                run.font.name = "Arial"

                run.font.size = Pt(20)

                run.font.color.rgb = RGBColor(29, 78, 216)

                paragraph.paragraph_format.space_after = Pt(12)

            else:

                heading = document.add_heading(

                    heading_text, level=2 if level == 2 else 3

                )

                heading.paragraph_format.space_before = Pt(10)

                heading.paragraph_format.space_after = Pt(5)



                for run in heading.runs:

                    run.font.name = "Arial"

                    run.font.color.rgb = RGBColor(29, 78, 216)

            continue



        if re.match(r"^[-*+]\s+", stripped):

            text = re.sub(r"^[-*+]\s+", "", stripped)

            paragraph = document.add_paragraph(style="List Bullet")

            paragraph.paragraph_format.space_after = Pt(3)

            paragraph.add_run(clean_markdown_line(text))

            continue



        if re.match(r"^\d+[.)]\s+", stripped):

            text = re.sub(r"^\d+[.)]\s+", "", stripped)

            paragraph = document.add_paragraph(style="List Number")

            paragraph.paragraph_format.space_after = Pt(3)

            paragraph.add_run(clean_markdown_line(text))

            continue



        paragraph = document.add_paragraph(clean_markdown_line(stripped))

        paragraph.paragraph_format.space_after = Pt(6)

        paragraph.paragraph_format.line_spacing = 1.15



        for run in paragraph.runs:

            run.font.name = "Arial"

            run.font.size = Pt(10)





@app.route("/api/download-career-docx", methods=["POST"])

def download_career_docx():

    answer, filename, error = get_career_document_data()



    if error:

        return error



    document = Document()

    section = document.sections[0]

    section.top_margin = Inches(0.7)

    section.bottom_margin = Inches(0.7)

    section.left_margin = Inches(0.8)

    section.right_margin = Inches(0.8)



    document.styles["Normal"].font.name = "Arial"

    document.styles["Normal"].font.size = Pt(10)



    add_markdown_to_word(document, answer)



    file_buffer = io.BytesIO()

    document.save(file_buffer)

    file_buffer.seek(0)



    return send_file(

        file_buffer,

        as_attachment=True,

        download_name=f"{filename}.docx",

        mimetype=(

            "application/vnd.openxmlformats-officedocument."

            "wordprocessingml.document"

        ),

    )





@app.route("/api/download-career-pdf", methods=["POST"])

def download_career_pdf():

    answer, filename, error = get_career_document_data()



    if error:

        return error



    file_buffer = io.BytesIO()

    pdf = SimpleDocTemplate(

        file_buffer,

        pagesize=A4,

        rightMargin=0.7 * inch,

        leftMargin=0.7 * inch,

        topMargin=0.7 * inch,

        bottomMargin=0.7 * inch,

        title=filename.replace("_", " "),

    )



    styles = getSampleStyleSheet()



    styles.add(ParagraphStyle(

        name="CareerHeading",

        parent=styles["Heading1"],

        fontName="Helvetica-Bold",

        fontSize=16,

        leading=20,

        spaceAfter=10,

        textColor=colors.HexColor("#1D4ED8"),

    ))



    styles.add(ParagraphStyle(

        name="CareerSubheading",

        parent=styles["Heading2"],

        fontName="Helvetica-Bold",

        fontSize=12,

        leading=15,

        spaceBefore=8,

        spaceAfter=5,

    ))



    styles.add(ParagraphStyle(

        name="CareerBody",

        parent=styles["BodyText"],

        fontName="Helvetica",

        fontSize=10,

        leading=14,

        spaceAfter=6,

    ))



    styles.add(ParagraphStyle(

        name="CareerBullet",

        parent=styles["BodyText"],

        fontName="Helvetica",

        fontSize=10,

        leading=14,

        leftIndent=16,

        firstLineIndent=-9,

        spaceAfter=4,

    ))



    story = []



    for line in answer.splitlines():

        stripped = line.strip()



        if not stripped:

            story.append(Spacer(1, 5))

            continue



        if stripped in ("---", "***", "___"):

            story.append(HRFlowable(

                width="100%",

                thickness=0.6,

                color=colors.lightgrey,

                spaceBefore=4,

                spaceAfter=8,

            ))

            continue



        heading_match = re.match(r"^(#{1,3})\s+(.+)$", stripped)



        if heading_match:

            level = len(heading_match.group(1))

            heading_text = escape(

                clean_markdown_line(heading_match.group(2))

            )

            style = (

                styles["CareerHeading"]

                if level == 1

                else styles["CareerSubheading"]

            )

            story.append(Paragraph(heading_text, style))

            continue



        if re.match(r"^[-*+]\s+", stripped):

            bullet_text = clean_markdown_line(

                re.sub(r"^[-*+]\s+", "", stripped)

            )

            story.append(Paragraph(

                "&#8226; " + escape(bullet_text),

                styles["CareerBullet"],

            ))

            continue



        if re.match(r"^\d+[.)]\s+", stripped):

            match = re.match(r"^(\d+)[.)]\s+(.+)$", stripped)

            number = match.group(1)

            item_text = clean_markdown_line(match.group(2))

            story.append(Paragraph(

                f"{number}. {escape(item_text)}",

                styles["CareerBullet"],

            ))

            continue



        story.append(Paragraph(

            escape(clean_markdown_line(stripped)),

            styles["CareerBody"],

        ))



    pdf.build(story)

    file_buffer.seek(0)



    return send_file(

        file_buffer,

        as_attachment=True,

        download_name=f"{filename}.pdf",

        mimetype="application/pdf",

    )


    
# =========================================================
# PYTHON ASSESSMENT - MCQ SCORING
# =========================================================

@app.route("/api/assessments/score-mcq", methods=["POST"])
def score_assessment_mcq():

    data = request.get_json(silent=True) or {}

    level = str(data.get("level", "")).lower().strip()
    answers = data.get("answers", {})

    allowed_levels = ["beginner", "intermediate", "advanced", "general"]

    if level not in allowed_levels:
        return jsonify({
            "success": False,
            "error": "Invalid assessment level."
        }), 400

    if not isinstance(answers, dict):
        return jsonify({
            "success": False,
            "error": "Answers must be submitted as an object."
        }), 400

    if level == "general":
        questions = get_general_assessment()
    else:
        questions = get_questions(level)

    mcq_questions = [
        question for question in questions
        if question.get("type") == "mcq"
    ]

    correct_answers = 0
    answered_questions = 0

    for question in mcq_questions:

        question_id = question["id"]

        if question_id not in answers:
            continue

        submitted_answer = answers[question_id]

        if (
            isinstance(submitted_answer, int)
            and not isinstance(submitted_answer, bool)
            and 0 <= submitted_answer < len(question["options"])
        ):
            answered_questions += 1

            if submitted_answer == question["answer"]:
                correct_answers += 1

    return jsonify({
        "success": True,
        "level": level,
        "correct_answers": correct_answers,
        "answered_questions": answered_questions,
        "total_questions": len(mcq_questions),
        "score": correct_answers,
        "max_score": 30
    })



# =========================================================
# PYTHON ASSESSMENT - QUESTION RETRIEVAL
# =========================================================


@app.route("/api/assessments/questions", methods=["GET"])
def get_assessment_questions():

    level = request.args.get("level", "").lower().strip()

    allowed_levels = ["beginner", "intermediate", "advanced", "general"]

    if level not in allowed_levels:
        return jsonify({
            "success": False,
            "error": "Choose beginner, intermediate, advanced, or general."
        }), 400

    if level == "general":
        questions = get_general_assessment()
    else:
        questions = get_questions(level)

    public_questions = []

    for question in questions:
        question_type = question.get("type")

        if question_type == "mcq":
            public_question = {
                "id": question["id"],
                "type": "mcq",
                "question": question["question"],
                "options": question["options"]
            }

        elif question_type == "coding":
            public_question = {
                "id": question["id"],
                "type": "coding",
                "title": question["title"],
                "question": question["question"],
                "starter_code": question["starter_code"],
                "max_points": question["max_points"],
                "test_cases": question["test_cases"],
            }

        elif question_type == "subjective":
            public_question = {
                "id": question["id"],
                "type": "subjective",
                "title": question["title"],
                "question": question["question"],
                "max_points": question["max_points"]
            }

        else:
            continue

        public_questions.append(public_question)

    return jsonify({
        "success": True,
        "level": level,
        "total_questions": len(public_questions),
        "questions": public_questions
    })


@app.route("/api/assessments/mark-subjective", methods=["POST"])
def mark_subjective_answer():
    data = request.get_json(silent=True) or {}

    level = str(data.get("level", "")).lower().strip()
    question_id = data.get("question_id", "")
    learner_answer = data.get("answer", "")

    allowed_levels = ["beginner", "intermediate", "advanced", "general"]

    if level not in allowed_levels:
        return jsonify({
            "success": False,
            "error": "Invalid assessment level."
        }), 400

    if not isinstance(question_id, str) or not question_id.strip():
        return jsonify({
            "success": False,
            "error": "Question ID is required."
        }), 400

    if not isinstance(learner_answer, str) or not learner_answer.strip():
        return jsonify({
            "success": False,
            "error": "Please provide your answer."
        }), 400

    if len(learner_answer) > 10000:
        return jsonify({
            "success": False,
            "error": "Your answer is too long."
        }), 400

    # Retrieve trusted questions from the question bank.
    if level == "general":
        questions = get_general_assessment()
    else:
        questions = get_questions(level)

    question = next(
        (
            q for q in questions
            if q.get("id") == question_id
            and q.get("type") == "subjective"
        ),
        None
    )

    if question is None:
        return jsonify({
            "success": False,
            "error": "Subjective question not found."
        }), 404

    max_points = question.get("max_points", 10)
    rubric = question.get("rubric", {})
    expected_concepts = question.get("expected_concepts", [])

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    if not api_key:
        return jsonify({
            "success": False,
            "error": "Gemini API key is missing."
        }), 500

    prompt = f"""
You are an experienced technical internship assessment examiner.

Evaluate the learner's answer fairly.

ASSESSMENT QUESTION:
{question.get("question", "")}

MAXIMUM AVAILABLE POINTS:
{max_points}

MARKING RUBRIC:
{json.dumps(rubric)}

EXPECTED CONCEPTS:
{json.dumps(expected_concepts)}

LEARNER'S ANSWER:
{learner_answer}

MARKING INSTRUCTIONS:
1. Award marks based on the accuracy and relevance of the answer.
2. Give partial marks when the learner demonstrates partial understanding.
3. Do not award marks for incorrect or irrelevant claims.
4. Do not require exact wording if the meaning is correct.
5. Consider every part of the question.
6. Use the marking rubric to guide the score.
7. Never award more than the maximum available points.
8. Be fair to beginners.

Return ONLY a valid JSON object in this format:
{{
    "score": 0,
    "feedback": "Clear explanation of the learner's performance.",
    "strengths": ["A demonstrated strength"],
    "improvements": ["A specific area to improve"]
}}
"""

    try:
        gemini_client = genai.Client(api_key=api_key)

        response = gemini_client.models.generate_content(
            model=model,
            contents=prompt
        )

        response_text = response.text.strip()

        # Handle responses that may contain JSON code fences.
        if response_text.startswith("```"):
            response_text = response_text.replace("```json", "", 1)
            response_text = response_text.replace("```", "").strip()

        result = json.loads(response_text)

        score = result.get("score", 0)

        if (
            isinstance(score, bool)
            or not isinstance(score, (int, float))
        ):
            score = 0

        score = max(0, min(float(score), float(max_points)))

        return jsonify({
            "success": True,
            "question_id": question_id,
            "score": score,
            "max_points": max_points,
            "feedback": str(result.get("feedback", "")),
            "strengths": result.get("strengths", []),
            "improvements": result.get("improvements", [])
        })

    except json.JSONDecodeError:
        return jsonify({
            "success": False,
            "error": "The marking service returned an invalid response. Please try again."
        }), 502

    except Exception as error:
        print("Subjective marking error:", error)

        return jsonify({
            "success": False,
            "error": "Unable to mark this answer right now. Please try again."
        }), 500



if __name__ == "__main__":

    app.run(debug=True)
