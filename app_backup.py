from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    send_file,
)
from database import initialize_database, get_db_connection

from docx import Document
from docx.shared import Inches, Pt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
    Preformatted,
)

import io
import re
import os
from xml.sax.saxutils import escape
from ollama import Client


OLLAMA_HOST = os.environ.get(
    "OLLAMA_HOST",
    "http://127.0.0.1:11434"
)

OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:3b")

ollama_client = Client(host=OLLAMA_HOST)

app = Flask(__name__)

# Initialize the database when the application starts.
initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


# GET: Retrieve all learning goals.
@app.route("/api/goals", methods=["GET"])
def get_goals():
    connection = get_db_connection()

    try:
        rows = connection.execute("""
            SELECT id, title, description, completed
            FROM learning_goals
            ORDER BY id DESC
        """).fetchall()

        goals = [
            {
                "id": row["id"],
                "title": row["title"],
                "description": row["description"],
                "completed": bool(row["completed"]),
            }
            for row in rows
        ]

        return jsonify(goals)

    finally:
        connection.close()


# POST: Create a new learning goal.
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


# PUT: Edit an existing learning goal.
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
        existing_goal = connection.execute("""
            SELECT id, title, description, completed
            FROM learning_goals
            WHERE id = ?
        """, (goal_id,)).fetchone()

        if existing_goal is None:
            return jsonify({"error": "Learning goal not found."}), 404

        new_title = (
            title.strip() if title is not None else existing_goal["title"]
        )

        new_description = (
            description.strip()
            if description is not None
            else existing_goal["description"]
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
            "completed": bool(existing_goal["completed"]),
        })

    finally:
        connection.close()


# PATCH: Mark a goal as completed or incomplete.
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


# DELETE: Remove a learning goal.
@app.route("/api/goals/<int:goal_id>", methods=["DELETE"])
def delete_goal(goal_id):
    connection = get_db_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM learning_goals WHERE id = ?",
            (goal_id,),
        )

        if cursor.rowcount == 0:
            return jsonify({"error": "Learning goal not found."}), 404

        connection.commit()

        return jsonify({
            "message": "Learning goal deleted successfully."
        })

    finally:
        connection.close()


        
# PUT: Update an existing study note.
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


# DELETE: Remove one study note.
@app.route("/api/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    connection = get_db_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM notes WHERE id = ?",
            (note_id,)
        )

        if cursor.rowcount == 0:
            return jsonify({"error": "Study note not found."}), 404

        connection.commit()

        return jsonify({
            "message": "Study note deleted successfully."
        })

    finally:
        connection.close()


# DELETE: Remove all study notes.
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



# GET: Retrieve all study notes.
@app.route("/api/notes", methods=["GET"])
def get_notes():
    connection = get_db_connection()

    try:
        rows = connection.execute("""
            SELECT id, title, content, created_at
            FROM notes
            ORDER BY id DESC
        """).fetchall()

        notes = [
            {
                "id": row["id"],
                "title": row["title"],
                "content": row["content"],
                "created_at": row["created_at"],
            }
            for row in rows
        ]

        return jsonify(notes)

    finally:
        connection.close()


# POST: Save a study note.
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

        
# ==========================================
# LEARNING RESOURCES API
# ==========================================

# GET: Retrieve all learning resources.
@app.route("/api/resources", methods=["GET"])
def get_resources():
    connection = get_db_connection()

    try:
        rows = connection.execute("""
            SELECT id, title, url, description, created_at
            FROM resources
            ORDER BY id DESC
        """).fetchall()

        resources = [
            {
                "id": row["id"],
                "title": row["title"],
                "url": row["url"],
                "description": row["description"],
                "created_at": row["created_at"],
            }
            for row in rows
        ]

        return jsonify(resources)

    finally:
        connection.close()


# POST: Save a new learning resource.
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
        return jsonify({"error": "Resource description must be text."}), 400

    title = title.strip()
    url = url.strip()
    description = description.strip()

    from urllib.parse import urlparse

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


# DELETE: Remove one learning resource.
@app.route("/api/resources/<int:resource_id>", methods=["DELETE"])
def delete_resource(resource_id):
    connection = get_db_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM resources WHERE id = ?",
            (resource_id,)
        )

        if cursor.rowcount == 0:
            return jsonify({"error": "Learning resource not found."}), 404

        connection.commit()

        return jsonify({
            "message": "Learning resource deleted successfully."
        })

    finally:
        connection.close()

        

# ==========================================
# SKILLBRIDGE AI LEARNING ASSISTANT
# ==========================================

@app.route("/api/assistant", methods=["POST"])
def learning_assistant():
    
    data = request.get_json(silent=True) or {}
    question = data.get("question", "")
    previous_question = data.get("previousQuestion", "")

    if not isinstance(previous_question, str):
     previous_question = ""


    if not isinstance(question, str) or not question.strip():
        return jsonify({"error": "Please enter a question."}), 400

    q = question.lower().strip()
    answers = []

    
    previous_q = previous_question.lower().strip()

    # FOLLOW-UP QUESTIONS
    follow_up_phrases = [
        "give me another example",
        "another example",
        "explain it more simply",
        "explain more simply",
        "explain it simply",
        "make it simpler",
        "explain more",
        "give me an example",
        "give me practice questions",
        "give me exercises",
        "quiz me",
        "give me a quiz"
    ]

    

    is_practice_request = (
        "practice question" in q
        or "practice exercise" in q
        or "quiz me" in q
        or "give me a quiz" in q
    )

    is_follow_up = (
        any(phrase in q for phrase in follow_up_phrases)
        or is_practice_request
    )



    
    if is_practice_request or (is_follow_up and previous_q):

        
        topic_text = q + " " + previous_q

        if "javascript" in topic_text or "java script" in topic_text:
            topic = "JavaScript"
        elif "python" in topic_text:
            topic = "Python"
        elif "html" in topic_text:
            topic = "HTML"
        elif "css" in topic_text or "styling" in topic_text:
            topic = "CSS"
        elif "flask" in topic_text:
            topic = "Flask"
        elif any(word in topic_text for word in [
            "database", "databases", "sqlite", "sql", "query"
        ]):
            topic = "Databases and SQL"
        else:
            topic = "programming"


        
        if is_practice_request or "quiz" in q or "exercises" in q:

            follow_up_answer = (
                f"PRACTICE QUESTIONS: {topic}\n\n"
                f"1. What is {topic} used for?\n"
                f"2. Explain one important concept in {topic}.\n"
                f"3. Give a simple example related to {topic}.\n"
                f"4. Describe one common mistake beginners make.\n"
                f"5. Create a small exercise using {topic}.\n\n"
                "Try answering these questions yourself. "
                "You can send me your answers for feedback."
            )
        elif "simply" in q or "simpler" in q:
            follow_up_answer = (
                f"{topic}, explained simply:\n\n"
                f"{topic} is a technology or subject you can learn "
                "step by step. Start with one basic concept, study a "
                "small example, and practise changing it yourself.\n\n"
                f"Your previous question was about {topic}. "
                "Tell me the specific part you find confusing if "
                "you want a more focused explanation."
            )
        else:
            follow_up_answer = (
                f"ANOTHER EXAMPLE: {topic}\n\n"
                f"Let's continue learning {topic} with a small example.\n\n"
                "Try creating a simple program or webpage, changing "
                "one part of it, and observing what happens.\n\n"
                "Tell me which specific concept you want an example "
                "for, and I can guide you through it."
            )

        return jsonify({
            "answer": follow_up_answer,
            "mode": "prepared_response"
        })


    # GREETINGS
    if q in ["hi", "hello", "hey", "good morning",
             "good afternoon", "good evening"]:
        return jsonify({
            "answer": (
                "Hello! Welcome to SkillBridge AI. "
                "You can ask me about Python, HTML, CSS, JavaScript, "
                "Flask, databases, or study planning. "
                "What would you like to learn?"
            ),
            "mode": "prepared_response"
        })

    # PYTHON
    if "python" in q:
        if any(word in q for word in [
            "beginner", "roadmap", "need to know", "learn first",
            "start learning", "basics", "where do i start"
        ]):
            answers.append(
                "PYTHON BEGINNER ROADMAP\n\n"
                "1. Variables: store information in names.\n"
                "2. Data types: strings, integers, floats, and booleans.\n"
                "3. Input and output: use input() and print().\n"
                "4. Conditions: use if, elif, and else.\n"
                "5. Loops: repeat actions with for and while.\n"
                "6. Lists and dictionaries: organize collections of data.\n"
                "7. Functions: create reusable code with def.\n"
                "8. Files and errors: learn file handling and try/except.\n\n"
                "Practice by building a calculator, quiz, and to-do list."
            )
        elif "variable" in q or "variables" in q:
            answers.append(
                "PYTHON VARIABLES\n\n"
                "A variable is a name used to store a value.\n\n"
                "Example:\n"
                "name = 'David'\n"
                "age = 20\n"
                "print(name)\n"
                "print(age)\n\n"
                "Here, name stores text and age stores a number. "
                "Choose meaningful variable names."
            )
        elif "function" in q or "functions" in q:
            answers.append(
                "PYTHON FUNCTIONS\n\n"
                "A function is a reusable block of code defined using def.\n\n"
                "Example:\n"
                "def greet(name):\n"
                "    print('Hello, ' + name)\n\n"
                "greet('David')\n\n"
                "The function accepts a name and prints a greeting. "
                "Functions help organize code and avoid repetition."
            )
        elif "loop" in q or "loops" in q:
            answers.append(
                "PYTHON LOOPS\n\n"
                "Loops repeat instructions.\n\n"
                "Example:\n"
                "for number in range(1, 4):\n"
                "    print(number)\n\n"
                "Output: 1, 2, 3. A for loop can iterate over a sequence. "
                "A while loop repeats while its condition is true."
            )
        else:
            answers.append(
                "WHAT IS PYTHON?\n\n"
                "Python is a high-level, general-purpose programming "
                "language known for its readable syntax. It is used in "
                "web development, automation, data analysis, artificial "
                "intelligence, and many other areas.\n\n"
                "Example:\n"
                "print('Hello, world!')\n\n"
                "This displays a message. Python is a good language "
                "for beginners because its syntax is often easy to read."
            )

    # HTML
    if "html" in q:
        if "form" in q or "forms" in q or "submit" in q:
            answers.append(
                "HTML FORMS\n\n"
                "HTML forms collect information from users. They can "
                "contain labels, text inputs, email inputs, and buttons.\n\n"
                "Example:\n"
                "<form>\n"
                "  <label for=\"name\">Your name:</label>\n"
                "  <input id=\"name\" name=\"name\" type=\"text\">\n"
                "  <button type=\"submit\">Submit</button>\n"
                "</form>\n\n"
                "A real application usually needs a backend or JavaScript "
                "to validate and process submitted data."
            )
        elif any(word in q for word in [
            "webpage", "web page", "website", "create a page"
        ]):
            answers.append(
                "CREATING AN HTML WEBPAGE\n\n"
                "1. Create a file named index.html.\n"
                "2. Add the basic HTML document structure.\n"
                "3. Put content inside the body element.\n"
                "4. Link a CSS file to style the page.\n"
                "5. Open the file in your browser to test it.\n\n"
                "Practise by creating a page with a heading, paragraph, "
                "picture, and links."
            )
        else:
            answers.append(
                "WHAT IS HTML?\n\n"
                "HTML stands for HyperText Markup Language. It defines "
                "the structure and content of webpages using elements "
                "such as headings, paragraphs, images, links, and forms.\n\n"
                "Example:\n"
                "<h1>My First Page</h1>\n"
                "<p>Hello, world!</p>\n\n"
                "HTML structures content, CSS styles it, and JavaScript "
                "adds interactivity."
            )

    # CSS
    if "css" in q or "styling" in q or "stylesheets" in q:
        answers.append(
            "CSS — CASCADING STYLE SHEETS\n\n"
            "CSS controls the appearance of webpages, including colors, "
            "fonts, spacing, layouts, and responsiveness.\n\n"
            "Example:\n"
            "h1 {\n"
            "    color: blue;\n"
            "    font-size: 32px;\n"
            "}\n\n"
            "Start with selectors, properties, the box model, Flexbox, "
            "Grid, and media queries. Practise by styling an HTML page."
        )

    # JAVASCRIPT
    if "javascript" in q or "java script" in q:
        js_answers = []

        if "function" in q or "functions" in q:
            js_answers.append(
                "JAVASCRIPT FUNCTIONS\n\n"
                "A function is reusable code that performs a task.\n\n"
                "function greet(name) {\n"
                "    return 'Hello, ' + name;\n"
                "}\n\n"
                "console.log(greet('David'));\n"
                "Output: Hello, David\n\n"
                "The parameter name receives the argument 'David'. "
                "The return statement sends a value back to the caller.\n\n"
                "Practice: Write a function called square that returns "
                "a number multiplied by itself."
            )

        if "loop" in q or "loops" in q or "iteration" in q:
            js_answers.append(
                "JAVASCRIPT LOOPS\n\n"
                "Loops repeat a block of code.\n\n"
                "for (let i = 1; i <= 5; i++) {\n"
                "    console.log(i);\n"
                "}\n\n"
                "This prints 1 through 5. The counter starts at 1, "
                "continues while i is at most 5, and increases by 1.\n\n"
                "Other loops include while and do...while.\n"
                "Practice: Print numbers from 1 to 10."
            )

        if "array" in q or "arrays" in q:
            js_answers.append(
                "JAVASCRIPT ARRAYS\n\n"
                "An array stores multiple values in one variable.\n\n"
                "let skills = ['Python', 'JavaScript', 'HTML'];\n"
                "console.log(skills[0]);\n\n"
                "Output: Python\n\n"
                "Array indexes start at 0. You can add an item with:\n"
                "skills.push('CSS');\n\n"
                "Practice: Create an array of five skills and print "
                "the third skill."
            )

        if "variable" in q or "variables" in q or "data type" in q:
            js_answers.append(
                "JAVASCRIPT VARIABLES AND DATA TYPES\n\n"
                "Variables store information.\n\n"
                "let name = 'David';\n"
                "const age = 23;\n"
                "let isLearning = true;\n\n"
                "Common types include strings, numbers, booleans, "
                "undefined, null, objects, and arrays. Use let when "
                "you need reassignment and const when you do not "
                "plan to reassign the variable."
            )

        if "condition" in q or "if statement" in q:
            js_answers.append(
                "JAVASCRIPT CONDITIONS\n\n"
                "Conditions allow a program to make decisions.\n\n"
                "let score = 75;\n"
                "if (score >= 50) {\n"
                "    console.log('Pass');\n"
                "} else {\n"
                "    console.log('Fail');\n"
                "}\n\n"
                "Output: Pass\n\n"
                "Practise by checking whether a student passed an exam."
            )

        if not js_answers:
            js_answers.append(
                "JAVASCRIPT BEGINNER GUIDE\n\n"
                "JavaScript makes webpages interactive. Learn:\n"
                "1. Variables and data types.\n"
                "2. Operators and conditions.\n"
                "3. Loops.\n"
                "4. Functions.\n"
                "5. Arrays and objects.\n"
                "6. DOM manipulation and event listeners.\n\n"
                "Example:\n"
                "let name = 'David';\n"
                "console.log('Hello, ' + name);"
            )

        answers.extend(js_answers)

    # FLASK
    if "flask" in q:
        answers.append(
            "WHAT IS FLASK?\n\n"
            "Flask is a lightweight Python web framework. It helps you "
            "build web applications and APIs.\n\n"
            "Learn how to create an app, define routes with @app.route, "
            "handle GET and POST requests, render HTML templates, return "
            "JSON, and connect a database.\n\n"
            "Your SkillBridge AI project is a useful way to practise."
        )

    # DATABASES AND SQL
    if any(word in q for word in [
        "database", "databases", "sqlite", "sql", "query"
    ]):
        answers.append(
            "DATABASES AND SQL\n\n"
            "A database stores and organizes information. SQLite is a "
            "lightweight database suitable for many small applications.\n\n"
            "Learn these concepts:\n"
            "- Tables, rows, and columns.\n"
            "- SELECT: retrieve data.\n"
            "- INSERT: add data.\n"
            "- UPDATE: change existing data.\n"
            "- DELETE: remove data.\n\n"
            "Practise creating a table and saving, retrieving, and "
            "updating records."
        )

    # STUDY PLANNING
    if any(phrase in q for phrase in [
        "study plan", "study schedule", "how do i study",
        "manage my time", "procrastination"
    ]):
        answers.append(
            "STUDY PLANNING\n\n"
            "1. Choose one specific learning goal.\n"
            "2. Study for 25 minutes without distractions.\n"
            "3. Take a 5-minute break.\n"
            "4. Practise with a small exercise.\n"
            "5. Write a summary in your Study Notes.\n"
            "6. Review your progress at the end of the day.\n\n"
            "Start with a manageable routine and increase your study "
            "time gradually."
        )

    # UNKNOWN QUESTION
    if not answers:
        answers.append(
            "I don't have a prepared answer for that exact question yet.\n\n"
            "Try asking about Python, HTML, CSS, JavaScript, Flask, "
            "databases, or study planning. You can also ask multiple "
            "questions about these topics in one message."
        )

    answer = "\n\n" + ("\n\n" + "=" * 35 + "\n\n").join(answers)

    return jsonify({
        "answer": answer,
        "mode": "prepared_response"
    })


# ==========================================
# CAREER ASSISTANT
# ==========================================


@app.route("/api/ollama-test", methods=["GET"])
def ollama_test():
    try:
        response = ollama_client.chat(
            model=OLLAMA_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": "Reply with exactly: SkillBridge AI is connected."
                }
            ],
            stream=False
        )

        return jsonify({
            "success": True,
            "answer": response["message"]["content"]
        })

    except Exception as error:
        app.logger.exception("Ollama connection test failed")

        return jsonify({
            "success": False,
            "error": str(error)
        }), 500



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
        "skills": "Recommend relevant career skills and a learning plan"
    }

    if task not in allowed_tasks:
        return jsonify({
            "success": False,
            "error": "Please select a valid career assistance service."
        }), 400

    if not isinstance(details, str):
        return jsonify({
            "success": False,
            "error": "Please enter your career details as text."
        }), 400

    details = details.strip()

    if not details:
        return jsonify({
            "success": False,
            "error": "Please enter some details before continuing."
        }), 400

    if len(details) > 8000:
        return jsonify({
            "success": False,
            "error": "Your details are too long. Please keep them under 8,000 characters."
        }), 400

    system_prompt = """
    You are SkillBridge AI, a helpful career development assistant.

    Give practical, clear, professional, and well-organized answers.
    Use headings and bullet points where appropriate.

    Never invent a user's qualifications, work experience, education,
    achievements, certificates, or personal information.

    If important information is missing, use clear placeholders such
    as [Your Name], [Company Name], or [Your Qualification].

    Tailor your answer to the user's actual details.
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
- If information is missing, use placeholders or clearly state
  that the user should provide the missing information.
- Do not claim that the user has experience they said they do not have.
- Use normal Markdown formatting, with real headings and bullet points.
- Do not put backslashes before Markdown symbols.
- Return only the requested result.

TASK-SPECIFIC REQUIREMENTS:
"""

    task_instructions = {
        "cv": """
Create ONLY a professional CV using the information supplied by the user.

Use exactly these headings:
Professional Profile
Skills
Education
Work Experience
Projects and Certifications

STRICT RULES:
- Use only facts explicitly provided by the user.
- Never invent skills, qualifications, education, experience,
  projects, certifications, achievements, or personal details.
- Include only skills the user explicitly confirms.
- If the user says they are learning Python, write "Learning Python".
- Do not invent troubleshooting, data entry, software updates,
  or other technical abilities.
- Use "Familiar with basic computer operations" instead of
  "Proficient" unless the user explicitly confirms proficiency.
- Write a short professional profile based only on confirmed facts.
- Use [Add your contact details] if contact details are missing.
- For missing education details, use one simple placeholder:
  [Add your education details]
- Never create nested or incomplete placeholders.
- Do not invent a city, graduation year, school, or qualification.
- If the user confirms they have no formal work experience,
  write "No formal work experience yet."
- If no projects or certifications are provided, write
  "No projects or certifications provided."
- Keep the CV concise and do not add unnecessary sections.
- Do not add an Additional Notes section or a conclusion.
- Do not include a cover letter, email, interview questions,
  or extra advice.
- Return only the CV in Markdown.
""",
        "cover_letter": """
Write ONLY a concise, professional cover letter using facts explicitly supplied by the user.

- Begin with: Dear Hiring Manager,
- Write two short body paragraphs.
- Use the job title only if supplied by the user.
- Never invent an employer, school, course, qualification, skill, project, experience, or achievement.
- If the user is learning Python, say only that they are learning Python.
- Describe basic computer operations accurately; do not imply advanced IT skills.
- Do not claim the user's skills qualify them for the job or match unspecified requirements.
- Do not invent company details, contact details, or dates.
- Thank the employer for considering the application.
- End with: Yours faithfully,
- Do not add a name placeholder; the app will not invent the user's name.
- Do not include a CV, interview questions, or an application email.
Return only the cover letter in Markdown.
""",
        "interview": """
Provide ONLY interview practice questions and sample answers
relevant to the target role and the user's actual background.
Do not include a CV, cover letter, or application email.
""",
        "application_email": """
Write ONLY a job application email with a subject line and email body.
Do not include a CV, cover letter, or interview questions.
""",
        "skills": """
Provide ONLY relevant skills recommendations and a practical
learning plan based on the user's current skills and goals.
Do not include a CV, cover letter, or application email.
"""
    }

    user_prompt += task_instructions[task]



    try:
        response = ollama_client.chat(
            model=OLLAMA_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            stream=False,
            options={
                "temperature": 0.4
            }
        )

        answer = response["message"]["content"].strip()

        if not answer:
            return jsonify({
                "success": False,
                "error": "The AI returned an empty answer. Please try again."
            }), 502

        if task == "cover_letter":
            # Remove common placeholders that should not appear in the letter.
            unwanted_placeholders = [
                r"\[Your Name\]",
                r"\[Your Company Name\]",
                r"\[Company Name\]",
                r"\[Your Address\]",
                r"\[City,?\s*Postcode\]",
                r"\[City, State, ZIP Code\]",
                r"\[Country\]",
                r"\[Email Address\]",
                r"\[Your Email Address\]",
                r"\[Phone Number\]",
                r"\[Your Phone Number\]",
                r"\[Your Contact Information\]",
                r"\[Date\]"
            ]
            for pattern in unwanted_placeholders:
                answer = re.sub(pattern, "", answer, flags=re.IGNORECASE)

            # Remove a known unsupported qualification phrase if generated.
            answer = re.sub(
                r",?\s*which I believe qualifies me for this role",
                "",
                answer,
                flags=re.IGNORECASE
            )

            # Clean up extra blank lines and whitespace.
            answer = re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", answer).strip()

        return jsonify({
            "success": True,
            "task": task,
            "answer": answer
        })

    except Exception as error:
        app.logger.exception("Career Assistant generation failed")
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500


    
# ==========================================
# CAREER DOCUMENT DOWNLOADS: WORD AND PDF
# ==========================================

def get_career_document_data():
    """Validate the career document submitted by the browser."""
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

    filename = allowed_tasks.get(task, "Career_Document")
    return answer.strip(), filename, None


def clean_markdown_line(line):
    """Convert basic Markdown formatting into readable document text."""
    line = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", line)
    line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
    line = re.sub(r"\*\*(.*?)\*\*", r"\1", line)
    line = re.sub(r"__(.*?)__", r"\1", line)
    line = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", line)
    line = re.sub(r"`([^`]+)`", r"\1", line)
    return line.strip()



def add_markdown_to_word(document, answer):
    """Format career documents neatly in Microsoft Word."""
    from docx.shared import Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    for line in answer.splitlines():
        stripped = line.strip()

        if not stripped:
            continue

        # Skip decorative Markdown separators.
        if stripped in ("---", "***", "___"):
            continue

        heading_match = re.match(r"^(#{1,3})\s+(.+)$", stripped)

        if heading_match:
            level = len(heading_match.group(1))
            text = clean_markdown_line(heading_match.group(2))

            if level == 1:
                paragraph = document.add_paragraph()
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

                run = paragraph.add_run(text)
                run.bold = True
                run.font.name = "Arial"
                run.font.size = Pt(20)
                run.font.color.rgb = RGBColor(29, 78, 216)

                paragraph.paragraph_format.space_after = Pt(12)

            else:
                heading = document.add_heading(text, level=2 if level == 2 else 3)
                heading.paragraph_format.space_before = Pt(10)
                heading.paragraph_format.space_after = Pt(5)

                for run in heading.runs:
                    run.font.name = "Arial"
                    run.font.color.rgb = RGBColor(29, 78, 216)

            continue

        # Format bullet points.
        if re.match(r"^[-*+]\s+", stripped):
            text = clean_markdown_line(
                re.sub(r"^[-*+]\s+", "", stripped)
            )
            paragraph = document.add_paragraph(
                style="List Bullet"
            )
            paragraph.paragraph_format.space_after = Pt(3)
            paragraph.add_run(text)
            continue

        # Format numbered lists.
        if re.match(r"^\d+[.)]\s+", stripped):
            text = clean_markdown_line(
                re.sub(r"^\d+[.)]\s+", "", stripped)
            )
            paragraph = document.add_paragraph(
                style="List Number"
            )
            paragraph.paragraph_format.space_after = Pt(3)
            paragraph.add_run(
                clean_markdown_line(
                    re.sub(r"^\d+[.)]\s+", "", stripped)
                )
            )
            continue

        # Format ordinary paragraphs.
        paragraph = document.add_paragraph(
            clean_markdown_line(stripped)
        )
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
            text = escape(clean_markdown_line(heading_match.group(2)))
            style = (
                styles["CareerHeading"]
                if level == 1
                else styles["CareerSubheading"]
            )
            story.append(Paragraph(text, style))
            continue

        if re.match(r"^[-*+]\s+", stripped):
            text = clean_markdown_line(
                re.sub(r"^[-*+]\s+", "", stripped)
            )
            story.append(Paragraph(
                "&#8226; " + escape(text),
                styles["CareerBullet"],
            ))
            continue

        if re.match(r"^\d+[.)]\s+", stripped):
            match = re.match(r"^(\d+)[.)]\s+(.+)$", stripped)
            number = match.group(1)
            text = clean_markdown_line(match.group(2))
            story.append(Paragraph(
                f"{number}. {escape(text)}",
                styles["CareerBullet"],
            ))
            continue

        text = escape(clean_markdown_line(stripped))
        story.append(Paragraph(text, styles["CareerBody"]))

    pdf.build(story)
    file_buffer.seek(0)

    return send_file(
        file_buffer,
        as_attachment=True,
        download_name=f"{filename}.pdf",
        mimetype="application/pdf",
    )

if __name__ == "__main__":
    app.run(debug=True)
