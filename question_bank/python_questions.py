
"""
SkillBridge AI - Python Internship Assessment Question Bank

Designed for:
- Internship assessments
- Entry-level programming tests
- Technical recruitment assessments
- Python problem-solving practice

Question types:
- mcq: Multiple-choice questions
- coding: Practical Python coding challenges
- subjective: Written explanation questions
"""

PYTHON_QUESTION_BANK = {
    "beginner": {
        "mcq": [
            {
                "id": "B-MCQ-001",
                "type": "mcq",
                "question": "What is the output of print(type(25))?",
                "options": [
                    "<class 'float'>",
                    "<class 'int'>",
                    "<class 'str'>",
                    "<class 'bool'>"
                ],
                "answer": 1,
                "explanation": "25 is an integer, so Python identifies its type as int."
            },
            {
                "id": "B-MCQ-002",
                "type": "mcq",
                "question": "What is the output of 17 % 5?",
                "options": ["2", "3", "5", "12"],
                "answer": 0,
                "explanation": "The modulo operator (%) returns the remainder. 17 divided by 5 leaves a remainder of 2."
            },
            {
                "id": "B-MCQ-003",
                "type": "mcq",
                "question": "Which Python statement correctly checks whether age is greater than or equal to 18?",
                "options": [
                    "if age => 18:",
                    "if age >= 18:",
                    "if age = 18:",
                    "if age <> 18:"
                ],
                "answer": 1,
                "explanation": "Python uses >= to mean greater than or equal to."
            },
            {
                "id": "B-MCQ-004",
                "type": "mcq",
                "question": "What is the output of len('Python')?",
                "options": ["5", "6", "7", "Python"],
                "answer": 1,
                "explanation": "The string Python contains six characters."
            },
            {
                "id": "B-MCQ-005",
                "type": "mcq",
                "question": "Which data structure stores unique values?",
                "options": ["List", "Tuple", "Set", "String"],
                "answer": 2,
                "explanation": "A Python set stores unique elements and removes duplicate values."
            },
            {
                "id": "B-MCQ-006",
                "type": "mcq",
                "question": "What is the output of bool(0)?",
                "options": ["True", "False", "0", "None"],
                "answer": 1,
                "explanation": "Zero is a falsy value in Python, so bool(0) returns False."
            },
            {
                "id": "B-MCQ-007",
                "type": "mcq",
                "question": "Which method converts a string to lowercase?",
                "options": [
                    "lower()",
                    "uppercase()",
                    "small()",
                    "case()"
                ],
                "answer": 0,
                "explanation": "The lower() string method returns a lowercase version of a string."
            },
            {
                "id": "B-MCQ-008",
                "type": "mcq",
                "question": "What does the break statement do inside a loop?",
                "options": [
                    "Skips one iteration",
                    "Ends the loop immediately",
                    "Restarts the loop",
                    "Pauses the program"
                ],
                "answer": 1,
                "explanation": "break immediately terminates the nearest enclosing loop."
            },
            {
                "id": "B-MCQ-009",
                "type": "mcq",
                "question": "Which function converts a numeric string such as '42' into an integer?",
                "options": ["str()", "float()", "int()", "input()"],
                "answer": 2,
                "explanation": "int('42') converts the string '42' into the integer 42."
            },
            {
                "id": "B-MCQ-010",
                "type": "mcq",
                "question": "What is the output of [10, 20, 30][1]?",
                "options": ["10", "20", "30", "1"],
                "answer": 1,
                "explanation": "Python lists use zero-based indexing. Index 1 refers to the second element, 20."
            }

            
            ,
            {
                "id": "B-MCQ-011",
                "type": "mcq",
                "question": "What is the output of the following code?\nx = 10\nx += 5\nprint(x)",
                "options": ["10", "15", "5", "105"],
                "answer": 1,
                "explanation": "The += operator adds 5 to the existing value of x. The result is 15."
            },
            {
                "id": "B-MCQ-012",
                "type": "mcq",
                "question": "Which loop is commonly used to iterate through each item in a list?",
                "options": ["if loop", "for loop", "switch loop", "define loop"],
                "answer": 1,
                "explanation": "A for loop can visit each item in an iterable such as a list."
            },
            {
                "id": "B-MCQ-013",
                "type": "mcq",
                "question": "What is the output of 'Python'[0]?",
                "options": ["P", "y", "n", "Python"],
                "answer": 0,
                "explanation": "Python uses zero-based indexing, so index 0 returns the first character, P."
            },
            {
                "id": "B-MCQ-014",
                "type": "mcq",
                "question": "Which operator checks whether two values are equal?",
                "options": ["=", "==", "!=", ">="],
                "answer": 1,
                "explanation": "The == operator compares two values for equality. A single = assigns a value."
            },
            {
                "id": "B-MCQ-015",
                "type": "mcq",
                "question": "What does the continue statement do inside a loop?",
                "options": [
                    "Stops the entire program",
                    "Ends the loop permanently",
                    "Skips the current iteration",
                    "Restarts the program"
                ],
                "answer": 2,
                "explanation": "continue skips the remaining code in the current iteration and moves to the next iteration."
            },
            {
                "id": "B-MCQ-016",
                "type": "mcq",
                "question": "What is the result of int(7.9)?",
                "options": ["8", "7.9", "7", "Error"],
                "answer": 2,
                "explanation": "int() removes the decimal part when converting a float to an integer. The result is 7."
            },
            {
                "id": "B-MCQ-017",
                "type": "mcq",
                "question": "Which statement correctly imports Python's math module?",
                "options": [
                    "include math",
                    "import math",
                    "using math",
                    "load math"
                ],
                "answer": 1,
                "explanation": "Python uses the import keyword to make a module available."
            },
            {
                "id": "B-MCQ-018",
                "type": "mcq",
                "question": "What is the output of 3 ** 2?",
                "options": ["6", "9", "5", "8"],
                "answer": 1,
                "explanation": "** is the exponentiation operator. 3 squared is 9."
            },
            {
                "id": "B-MCQ-019",
                "type": "mcq",
                "question": "Which value represents an empty or absent value in Python?",
                "options": ["False", "0", "None", "Empty"],
                "answer": 2,
                "explanation": "None represents the absence of a value in Python."
            },
            {
                "id": "B-MCQ-020",
                "type": "mcq",
                "question": "What is the output of [1, 2, 3].append(4)?",
                "options": ["[1, 2, 3, 4]", "4", "None", "Error"],
                "answer": 2,
                "explanation": "append() modifies the list but returns None. Printing the result of the append call displays None."
            },

            {
    "id": "B-MCQ-021",
    "type": "mcq",
    "question": "What is the output of print(10 // 3)?",
    "options": ["3.33", "3", "1", "4"],
    "answer": 1,
    "explanation": "The // operator performs floor division and returns the whole-number quotient."
},
{
    "id": "B-MCQ-022",
    "type": "mcq",
    "question": "Which data structure stores unique values?",
    "options": ["List", "Tuple", "Set", "Dictionary"],
    "answer": 2,
    "explanation": "A set stores unique elements and automatically removes duplicates."
},
{
    "id": "B-MCQ-023",
    "type": "mcq",
    "question": "What does len([10, 20, 30, 40]) return?",
    "options": ["3", "4", "10", "40"],
    "answer": 1,
    "explanation": "The len() function returns the number of items in a collection."
},
{
    "id": "B-MCQ-024",
    "type": "mcq",
    "question": "Which keyword is used to define a function in Python?",
    "options": ["function", "define", "def", "fun"],
    "answer": 2,
    "explanation": "Python uses the def keyword to define a function."
},
{
    "id": "B-MCQ-025",
    "type": "mcq",
    "question": "What is the output of print(bool(0))?",
    "options": ["True", "False", "0", "None"],
    "answer": 1,
    "explanation": "Zero is treated as a falsy value in Python."
},
{
    "id": "B-MCQ-026",
    "type": "mcq",
    "question": "Which method adds an item to the end of a list?",
    "options": ["add()", "insert()", "append()", "extend()"],
    "answer": 2,
    "explanation": "append() adds one item to the end of a list."
},
{
    "id": "B-MCQ-027",
    "type": "mcq",
    "question": "What is the output of print('data'.upper())?",
    "options": ["data", "Data", "DATA", "data.upper"],
    "answer": 2,
    "explanation": "The upper() string method converts letters to uppercase."
},
{
    "id": "B-MCQ-028",
    "type": "mcq",
    "question": "Which statement handles an exception in Python?",
    "options": ["if/else", "try/except", "for/while", "def/return"],
    "answer": 1,
    "explanation": "try/except is used to catch and handle exceptions."
},
{
    "id": "B-MCQ-029",
    "type": "mcq",
    "question": "What is the output of print(5 > 3 and 2 < 4)?",
    "options": ["True", "False", "5", "Error"],
    "answer": 0,
    "explanation": "Both comparisons are true, so the and expression returns True."
},
{
    "id": "B-MCQ-030",
    "type": "mcq",
    "question": "Which file mode opens a file for reading?",
    "options": ["w", "a", "r", "x"],
    "answer": 2,
    "explanation": "The r mode opens an existing file for reading."
}

        ],

               "coding": [
            {
                "id": "B-CODE-001",
                "type": "coding",
                "title": "Add Two Numbers",
                "question": "Write a function called add_numbers(a, b) that returns the sum of two numbers.",
                "starter_code": "def add_numbers(a, b):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [5, 3], "expected": 8},
                    {"input": [10, 20], "expected": 30},
                    {"input": [-2, 5], "expected": 3}
                ],
                "max_points": 10,
                "explanation": "Use the + operator to add both numbers and return the result."
            },
            {
                "id": "B-CODE-002",
                "type": "coding",
                "title": "Find Even Numbers",
                "question": "Write a function called get_even_numbers(numbers) that returns a list containing only the even numbers, preserving their original order.",
                "starter_code": "def get_even_numbers(numbers):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [[1, 2, 3, 4, 5, 6]], "expected": [2, 4, 6]},
                    {"input": [[1, 3, 5]], "expected": []},
                    {"input": [[]], "expected": []}
                ],
                "max_points": 10,
                "explanation": "Loop through the list and use the modulo operator (%) to check whether each number is divisible by 2."
            },
            {
                "id": "B-CODE-003",
                "type": "coding",
                "title": "Count Characters",
                "question": "Write a function called count_characters(text) that returns the number of characters in a string.",
                "starter_code": "def count_characters(text):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": ["Python"], "expected": 6},
                    {"input": ["Data Engineering"], "expected": 16},
                    {"input": [""], "expected": 0}
                ],
                "max_points": 10,
                "explanation": "Use Python's len() function to count the characters in a string, including spaces."
            },
            {
                "id": "B-CODE-004",
                "type": "coding",
                "title": "Find the Largest Number",
                "question": "Write a function called find_largest(numbers) that returns the largest number in a non-empty list.",
                "starter_code": "def find_largest(numbers):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [[4, 9, 2, 7]], "expected": 9},
                    {"input": [[-5, -2, -10]], "expected": -2},
                    {"input": [[100]], "expected": 100}
                ],
                "max_points": 10,
                "explanation": "Compare the numbers or use Python's max() function to find the largest value."
            },
            {
                "id": "B-CODE-005",
                "type": "coding",
                "title": "Reverse a String",
                "question": "Write a function called reverse_string(text) that returns the string in reverse order.",
                "starter_code": "def reverse_string(text):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": ["Python"], "expected": "nohtyP"},
                    {"input": ["Data"], "expected": "ataD"},
                    {"input": [""], "expected": ""}
                ],
                "max_points": 10,
                "explanation": "Python string slicing with [::-1] can reverse a string."
            },

                        {
                "id": "B-CODE-006",
                "type": "coding",
                "title": "Count Even Numbers",
                "question": "Write a function called count_even(numbers) that returns the number of even integers in a list.",
                "starter_code": "def count_even(numbers):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [[1, 2, 3, 4, 5, 6]], "expected": 3},
                    {"input": [[2, 4, 6, 8]], "expected": 4},
                    {"input": [[1, 3, 5]], "expected": 0}
                ],
                "max_points": 10,
                "explanation": "Loop through the list and count numbers whose remainder when divided by 2 is zero."
            },
            {
                "id": "B-CODE-007",
                "type": "coding",
                "title": "Remove Duplicates",
                "question": "Write a function called remove_duplicates(items) that returns a list containing each item only once, preserving the original order.",
                "starter_code": "def remove_duplicates(items):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [[1, 2, 2, 3, 1]], "expected": [1, 2, 3]},
                    {"input": [["a", "b", "a", "c"]], "expected": ["a", "b", "c"]},
                    {"input": [[]], "expected": []}
                ],
                "max_points": 10,
                "explanation": "Build a new list and add an item only if it has not already appeared."
            },
            {
                "id": "B-CODE-008",
                "type": "coding",
                "title": "Calculate Average",
                "question": "Write a function called calculate_average(numbers) that returns the average of a non-empty list of numbers.",
                "starter_code": "def calculate_average(numbers):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [[2, 4, 6]], "expected": 4},
                    {"input": [[10, 20]], "expected": 15},
                    {"input": [[5]], "expected": 5}
                ],
                "max_points": 10,
                "explanation": "Add all the numbers and divide their sum by the number of items."
            },
            {
                "id": "B-CODE-009",
                "type": "coding",
                "title": "Check for a Palindrome",
                "question": "Write a function called is_palindrome(word) that returns True if the word reads the same forward and backward, ignoring letter case.",
                "starter_code": "def is_palindrome(word):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": ["level"], "expected": True},
                    {"input": ["Madam"], "expected": True},
                    {"input": ["python"], "expected": False}
                ],
                "max_points": 10,
                "explanation": "Convert the word to lowercase and compare it with its reversed version."
            },
            {
                "id": "B-CODE-010",
                "type": "coding",
                "title": "Count Occurrences",
                "question": "Write a function called count_occurrences(items, target) that returns how many times target appears in the list.",
                "starter_code": "def count_occurrences(items, target):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [[1, 2, 2, 3, 2], 2], "expected": 3},
                    {"input": [["a", "b", "a"], "a"], "expected": 2},
                    {"input": [[1, 2, 3], 5], "expected": 0}
                ],
                "max_points": 10,
                "explanation": "Use a loop or the list count() method to count matching values."
            },
                        {
                "id": "B-CODE-011",
                "type": "coding",
                "title": "Find the Smallest Number",
                "question": "Write a function called find_smallest(numbers) that returns the smallest number in a non-empty list.",
                "starter_code": "def find_smallest(numbers):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [[4, 9, 2, 7]], "expected": 2},
                    {"input": [[-5, -2, -10]], "expected": -10},
                    {"input": [[100]], "expected": 100}
                ],
                "max_points": 10,
                "explanation": "Use min() or compare the numbers to find the smallest value."
            },
            {
                "id": "B-CODE-012",
                "type": "coding",
                "title": "Calculate Factorial",
                "question": "Write a function called factorial(n) that returns the factorial of a non-negative integer. The factorial of 0 is 1.",
                "starter_code": "def factorial(n):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [5], "expected": 120},
                    {"input": [3], "expected": 6},
                    {"input": [0], "expected": 1}
                ],
                "max_points": 10,
                "explanation": "Multiply all positive integers from 1 up to n. Remember that factorial(0) is 1."
            },
            {
                "id": "B-CODE-013",
                "type": "coding",
                "title": "Count Vowels",
                "question": "Write a function called count_vowels(text) that returns the number of vowels (a, e, i, o, u) in a string, ignoring letter case.",
                "starter_code": "def count_vowels(text):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": ["Python"], "expected": 1},
                    {"input": ["Education"], "expected": 5},
                    {"input": ["SKY"], "expected": 0}
                ],
                "max_points": 10,
                "explanation": "Convert the text to lowercase and count each character that belongs to the vowels a, e, i, o, or u."
            },
            {
                "id": "B-CODE-014",
                "type": "coding",
                "title": "Check Prime Number",
                "question": "Write a function called is_prime(n) that returns True if n is a prime number and False otherwise. Numbers below 2 are not prime.",
                "starter_code": "def is_prime(n):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [7], "expected": True},
                    {"input": [10], "expected": False},
                    {"input": [1], "expected": False},
                    {"input": [2], "expected": True}
                ],
                "max_points": 10,
                "explanation": "A prime number is greater than 1 and divisible only by 1 and itself."
            },
            {
                "id": "B-CODE-015",
                "type": "coding",
                "title": "Find Common Elements",
                "question": "Write a function called common_elements(list1, list2) that returns the elements present in both lists, without duplicates, preserving the order in which they first appear in list1.",
                "starter_code": "def common_elements(list1, list2):\n    # Write your code here\n    pass",
                "test_cases": [
                    {"input": [[1, 2, 3, 4], [3, 4, 5, 6]], "expected": [3, 4]},
                    {"input": [["a", "b", "c"], ["b", "c"]], "expected": ["b", "c"]},
                    {"input": [[1, 2], [3, 4]], "expected": []}
                ],
                "max_points": 10,
                "explanation": "Loop through the first list and collect items that also appear in the second list, avoiding duplicates."
            }
        ],

                "subjective": [
            {
                "id": "B-SUB-001",
                "type": "subjective",
                "title": "Lists vs Tuples",
                "question": "Explain two differences between a Python list and a tuple. Give one practical example of when you would use each.",
                "expected_concepts": [
                    "Lists are mutable",
                    "Tuples are immutable",
                    "Lists use square brackets",
                    "Tuples commonly use parentheses",
                    "Suitable practical examples"
                ],
                "rubric": {
                    "mutability": 4,
                    "syntax": 2,
                    "examples": 4
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-002",
                "type": "subjective",
                "title": "Conditional Statements",
                "question": "Explain the difference between if, elif, and else in Python. Give a simple example showing how they work together.",
                "expected_concepts": [
                    "if checks the first condition",
                    "elif checks another condition when previous conditions are false",
                    "else handles cases where no previous condition is true",
                    "Correct Python example"
                ],
                "rubric": {
                    "if": 2,
                    "elif": 3,
                    "else": 2,
                    "example": 3
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-003",
                "type": "subjective",
                "title": "Python Functions",
                "question": "What is a function in Python? Explain two benefits of using functions and provide a simple example.",
                "expected_concepts": [
                    "A function is a reusable block of code",
                    "Functions reduce code repetition",
                    "Functions improve code organization",
                    "Correct function definition and example"
                ],
                "rubric": {
                    "definition": 3,
                    "benefits": 4,
                    "example": 3
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-004",
                "type": "subjective",
                "title": "Break vs Continue",
                "question": "Explain the difference between break and continue in Python loops. Give a simple example of each.",
                "expected_concepts": [
                    "break terminates the nearest enclosing loop",
                    "continue skips the remaining code in the current iteration",
                    "Both are used inside loops",
                    "Correct examples"
                ],
                "rubric": {
                    "break": 3,
                    "continue": 3,
                    "examples": 4
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-005",
                "type": "subjective",
                "title": "Exception Handling",
                "question": "What is exception handling in Python? Explain how try and except work together and provide an example of handling a division-by-zero error.",
                "expected_concepts": [
                    "An exception is an error that occurs during program execution",
                    "try contains code that might raise an exception",
                    "except handles a matching exception",
                    "ZeroDivisionError is raised when dividing by zero",
                    "Correct example"
                ],
                "rubric": {
                    "definition": 2,
                    "try": 2,
                    "except": 2,
                    "example": 4
                },
                "max_points": 10
            },

                        {
                "id": "B-SUB-006",
                "type": "subjective",
                "title": "Python Dictionaries",
                "question": "What is a dictionary in Python? Explain how to create one, access a value using a key, and update an existing value. Give an example.",
                "expected_concepts": [
                    "A dictionary stores key-value pairs",
                    "Dictionaries use curly braces",
                    "Values can be accessed using their keys",
                    "Existing values can be updated using their keys",
                    "Correct Python example"
                ],
                "rubric": {
                    "definition": 2,
                    "creation": 2,
                    "accessing_values": 2,
                    "updating_values": 2,
                    "example": 2
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-007",
                "type": "subjective",
                "title": "Reading and Writing Files",
                "question": "Explain how Python can read data from a text file and write data into a text file. What is the purpose of the with statement when working with files?",
                "expected_concepts": [
                    "open() opens a file",
                    "Read mode uses 'r'",
                    "Write mode uses 'w'",
                    "The read() method can read file content",
                    "The write() method can write content",
                    "with helps close the file automatically"
                ],
                "rubric": {
                    "opening_files": 2,
                    "reading_and_writing": 4,
                    "with_statement": 4
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-008",
                "type": "subjective",
                "title": "Equality vs Identity",
                "question": "Explain the difference between the == operator and the is operator in Python. Give an example showing how they differ.",
                "expected_concepts": [
                    "== compares whether values are equal",
                    "is checks whether two references point to the same object",
                    "Two different objects can have equal values",
                    "Correct example"
                ],
                "rubric": {
                    "equality": 3,
                    "identity": 3,
                    "comparison_example": 4
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-009",
                "type": "subjective",
                "title": "Lists and Data Processing",
                "question": "Imagine you have a list of sales amounts for a shop. Explain how you would use a loop to calculate the total sales and count how many sales are greater than 1000.",
                "expected_concepts": [
                    "Iterate through the list using a loop",
                    "Maintain a variable for the total",
                    "Add each sale amount to the total",
                    "Use a condition to identify amounts greater than 1000",
                    "Maintain a counter for qualifying sales"
                ],
                "rubric": {
                    "loop": 2,
                    "total_calculation": 3,
                    "condition": 2,
                    "counter": 3
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-010",
                "type": "subjective",
                "title": "Debugging Python Programs",
                "question": "What is debugging in programming? Explain three steps you would take to find and fix an error in a Python program.",
                "expected_concepts": [
                    "Debugging means finding and fixing errors",
                    "Read the error message or traceback",
                    "Identify the line or section causing the problem",
                    "Check variable values and program logic",
                    "Test the correction"
                ],
                "rubric": {
                    "definition": 2,
                    "identifying_errors": 3,
                    "checking_logic": 2,
                    "testing_fixes": 3
                },
                "max_points": 10
            },

                        {
                "id": "B-SUB-011",
                "type": "subjective",
                "title": "Python Modules and Libraries",
                "question": "What is a Python module? Explain why programmers use modules and demonstrate how to import and use a module with a simple example.",
                "expected_concepts": [
                    "A module is a Python file containing reusable code",
                    "Modules help organize code",
                    "Modules allow code reuse",
                    "The import keyword makes a module available",
                    "Correct example such as importing math"
                ],
                "rubric": {
                    "definition": 2,
                    "benefits": 3,
                    "importing": 2,
                    "example": 3
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-012",
                "type": "subjective",
                "title": "Handling Invalid User Input",
                "question": "Suppose a Python program asks a user to enter their age. Explain how you would prevent the program from crashing if the user enters text instead of a number.",
                "expected_concepts": [
                    "Convert valid input using int()",
                    "Recognize that invalid text can raise ValueError",
                    "Use try and except to handle the error",
                    "Provide a helpful error message",
                    "Allow the user to try again"
                ],
                "rubric": {
                    "conversion": 2,
                    "error_identification": 2,
                    "exception_handling": 3,
                    "user_feedback": 3
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-013",
                "type": "subjective",
                "title": "Local and Global Variables",
                "question": "Explain the difference between local and global variables in Python. Give an example of where each type of variable can be accessed.",
                "expected_concepts": [
                    "A local variable is defined inside a function",
                    "A local variable is normally accessible within its function",
                    "A global variable is defined outside functions",
                    "Global variables can be accessed inside functions",
                    "The global keyword allows reassignment of a global variable inside a function"
                ],
                "rubric": {
                    "local_variable": 3,
                    "global_variable": 3,
                    "scope": 2,
                    "example": 2
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-014",
                "type": "subjective",
                "title": "Working with JSON Data",
                "question": "What is JSON? Explain how Python can convert a JSON string into a Python dictionary and convert a Python dictionary into a JSON string.",
                "expected_concepts": [
                    "JSON means JavaScript Object Notation",
                    "JSON is commonly used for data exchange",
                    "The json module handles JSON operations",
                    "json.loads() converts a JSON string into Python data",
                    "json.dumps() converts Python data into a JSON string"
                ],
                "rubric": {
                    "definition": 2,
                    "purpose": 2,
                    "loads": 3,
                    "dumps": 3
                },
                "max_points": 10
            },
            {
                "id": "B-SUB-015",
                "type": "subjective",
                "title": "Processing CSV Data",
                "question": "Imagine you receive a CSV file containing students' names and examination scores. Explain how Python can read the file, process the scores, and calculate the average score.",
                "expected_concepts": [
                    "CSV stores tabular data",
                    "Python provides the csv module",
                    "The file can be opened using open()",
                    "csv.reader() or csv.DictReader() can read records",
                    "Scores can be converted to numbers",
                    "The total score can be divided by the number of scores"
                ],
                "rubric": {
                    "csv_understanding": 2,
                    "reading_file": 2,
                    "processing_scores": 3,
                    "average_calculation": 3
                },
                "max_points": 10
            }  
        ]
    },

    "intermediate": {
               "mcq": [
            {
                "id": "I-MCQ-001",
                "type": "mcq",
                "question": "What is the output of the following code?\nnumbers = [1, 2, 3, 4]\nresult = [n * 2 for n in numbers if n % 2 == 0]\nprint(result)",
                "options": ["[2, 4, 6, 8]", "[4, 8]", "[2, 6]", "[1, 3]"],
                "answer": 1,
                "explanation": "The list comprehension selects only even numbers, 2 and 4, then multiplies each by 2."
            },
            {
                "id": "I-MCQ-002",
                "type": "mcq",
                "question": "What is the main purpose of a Python dictionary?",
                "options": [
                    "Store values in sorted order only",
                    "Store data as key-value pairs",
                    "Store only unique numeric values",
                    "Execute functions automatically"
                ],
                "answer": 1,
                "explanation": "A dictionary stores information as key-value pairs, allowing values to be accessed using their keys."
            },
            {
                "id": "I-MCQ-003",
                "type": "mcq",
                "question": "What does the following function return?\ndef calculate(a, b=5):\n    return a + b\nprint(calculate(3))",
                "options": ["3", "5", "8", "Error"],
                "answer": 2,
                "explanation": "The parameter b has a default value of 5. Therefore, 3 + 5 returns 8."
            },
            {
                "id": "I-MCQ-004",
                "type": "mcq",
                "question": "Which Python data structure is most suitable for storing key-value pairs such as student IDs and names?",
                "options": ["List", "Tuple", "Dictionary", "Set"],
                "answer": 2,
                "explanation": "A dictionary maps unique keys, such as student IDs, to their corresponding values."
            },
            {
                "id": "I-MCQ-005",
                "type": "mcq",
                "question": "What is the output of len(set([1, 2, 2, 3, 3, 3]))?",
                "options": ["6", "3", "4", "2"],
                "answer": 1,
                "explanation": "A set removes duplicate values, leaving 1, 2, and 3. Its length is 3."
            },
            {
                "id": "I-MCQ-006",
                "type": "mcq",
                "question": "Which keyword is used to create a class in Python?",
                "options": ["object", "class", "struct", "define"],
                "answer": 1,
                "explanation": "The class keyword defines a new class in Python."
            },
            {
                "id": "I-MCQ-007",
                "type": "mcq",
                "question": "What is the purpose of __init__ in a Python class?",
                "options": [
                    "To delete an object",
                    "To initialize an object's attributes",
                    "To import a module",
                    "To stop a class from being created"
                ],
                "answer": 1,
                "explanation": "__init__ is the initializer method called when a new instance is created."
            },
            {
                "id": "I-MCQ-008",
                "type": "mcq",
                "question": "Which method safely retrieves a dictionary value without raising KeyError when the key is missing?",
                "options": ["find()", "get()", "search()", "value()"],
                "answer": 1,
                "explanation": "dict.get() returns None or a supplied default when the requested key is absent."
            },
            {
                "id": "I-MCQ-009",
                "type": "mcq",
                "question": "What is the output of the following code?\ntry:\n    result = 10 / 0\nexcept ZeroDivisionError:\n    result = 'Invalid'\nprint(result)",
                "options": ["10", "0", "Invalid", "None"],
                "answer": 2,
                "explanation": "Dividing by zero raises ZeroDivisionError, which the except block handles by assigning 'Invalid'."
            },
            {
                "id": "I-MCQ-010",
                "type": "mcq",
                "question": "Which Python module provides functions for reading and writing CSV files?",
                "options": ["json", "csv", "math", "random"],
                "answer": 1,
                "explanation": "Python's built-in csv module provides tools such as reader() and DictReader() for processing CSV data."
            }, 

            
            {
                "id": "I-MCQ-011",
                "type": "mcq",
                "question": "What will this code print?\nnumbers = [5, 2, 8, 1]\nprint(sorted(numbers))",
                "options": [
                    "[5, 2, 8, 1]",
                    "[1, 2, 5, 8]",
                    "[8, 5, 2, 1]",
                    "None"
                ],
                "answer": 1,
                "explanation": "sorted() returns a new list arranged in ascending order."
            },
            {
                "id": "I-MCQ-012",
                "type": "mcq",
                "question": "What is the main purpose of enumerate() in Python?",
                "options": [
                    "To sort a list",
                    "To count the number of items only",
                    "To loop through items while also getting their index",
                    "To remove duplicate values"
                ],
                "answer": 2,
                "explanation": "enumerate() provides both the index and the value when looping through an iterable."
            },
            {
                "id": "I-MCQ-013",
                "type": "mcq",
                "question": "What will this code print?\na = [1, 2]\nb = a\nb.append(3)\nprint(a)",
                "options": [
                    "[1, 2]",
                    "[1, 2, 3]",
                    "[3]",
                    "Error"
                ],
                "answer": 1,
                "explanation": "Both variables refer to the same list, so changing it through b also changes what a refers to."
            },
            {
                "id": "I-MCQ-014",
                "type": "mcq",
                "question": "Which Python function combines elements from multiple iterables into pairs?",
                "options": [
                    "map()",
                    "filter()",
                    "zip()",
                    "enumerate()"
                ],
                "answer": 2,
                "explanation": "zip() combines corresponding elements from multiple iterables into tuples."
            },
            {
                "id": "I-MCQ-015",
                "type": "mcq",
                "question": "What will this code print?\ntext = 'PYTHON'\nprint(text[1:4])",
                "options": [
                    "PYT",
                    "YTH",
                    "THO",
                    "YTHO"
                ],
                "answer": 1,
                "explanation": "Slicing starts at index 1 and stops before index 4, producing YTH."
            },
            {
                "id": "I-MCQ-016",
                "type": "mcq",
                "question": "Which set operation returns elements that are present in both sets?",
                "options": [
                    "Union",
                    "Difference",
                    "Intersection",
                    "Symmetric difference"
                ],
                "answer": 2,
                "explanation": "Intersection returns only elements shared by both sets."
            },
            {
                "id": "I-MCQ-017",
                "type": "mcq",
                "question": "Which Python module is commonly used to read and write JSON data?",
                "options": [
                    "csv",
                    "json",
                    "sqlite3",
                    "math"
                ],
                "answer": 1,
                "explanation": "The json module provides functions such as json.load(), json.dump(), json.loads(), and json.dumps()."
            },
            {
                "id": "I-MCQ-018",
                "type": "mcq",
                "question": "What is the purpose of the finally block in exception handling?",
                "options": [
                    "It runs only when an exception occurs",
                    "It runs only when no exception occurs",
                    "It normally runs whether an exception occurs or not",
                    "It prevents all exceptions"
                ],
                "answer": 2,
                "explanation": "A finally block normally executes whether or not an exception occurs, making it useful for cleanup."
            },
            {
                "id": "I-MCQ-019",
                "type": "mcq",
                "question": "What does a Python generator commonly use to produce values one at a time?",
                "options": [
                    "return",
                    "yield",
                    "break",
                    "continue"
                ],
                "answer": 1,
                "explanation": "yield produces a value and suspends the generator, allowing it to continue later."
            },
            {
                "id": "I-MCQ-020",
                "type": "mcq",
                "question": "Which SQL statement is commonly used to retrieve records from a database in a Python data application?",
                "options": [
                    "INSERT",
                    "UPDATE",
                    "SELECT",
                    "DELETE"
                ],
                "answer": 2,
                "explanation": "SELECT retrieves records from database tables."
            },

            
            {
                "id": "I-MCQ-021",
                "type": "mcq",
                "question": "What is the main purpose of inheritance in Python?",
                "options": [
                    "To delete objects",
                    "To allow a class to reuse properties and methods of another class",
                    "To convert strings into numbers",
                    "To prevent functions from running"
                ],
                "answer": 1,
                "explanation": "Inheritance allows a child class to reuse and extend functionality from a parent class."
            },
            {
                "id": "I-MCQ-022",
                "type": "mcq",
                "question": "What will this code print?\nclass Student:\n    def __init__(self, name):\n        self.name = name\n\nstudent = Student('David')\nprint(student.name)",
                "options": [
                    "Student",
                    "name",
                    "David",
                    "Error"
                ],
                "answer": 2,
                "explanation": "The object stores David in its name attribute, which is accessed using student.name."
            },
            {
                "id": "I-MCQ-023",
                "type": "mcq",
                "question": "Which data structure is most suitable for implementing a queue using Python's collections module?",
                "options": [
                    "deque",
                    "set",
                    "frozenset",
                    "complex"
                ],
                "answer": 0,
                "explanation": "collections.deque supports efficient insertion and removal at both ends, making it suitable for queues."
            },
            {
                "id": "I-MCQ-024",
                "type": "mcq",
                "question": "What is the average time complexity of searching for a key in a Python dictionary?",
                "options": [
                    "O(n)",
                    "O(log n)",
                    "O(1)",
                    "O(n²)"
                ],
                "answer": 2,
                "explanation": "Dictionary lookup is O(1) on average, although worst-case lookup can be O(n)."
            },
            {
                "id": "I-MCQ-025",
                "type": "mcq",
                "question": "Which file mode allows you to add content to the end of an existing file?",
                "options": [
                    "'r'",
                    "'w'",
                    "'a'",
                    "'x'"
                ],
                "answer": 2,
                "explanation": "Append mode 'a' adds new content to the end of a file without removing its existing content."
            },
            {
                "id": "I-MCQ-026",
                "type": "mcq",
                "question": "What does this list comprehension produce?\nvalues = [1, 2, 3, 4, 5]\nresult = [x for x in values if x > 2]",
                "options": [
                    "[1, 2]",
                    "[3, 4, 5]",
                    "[2, 3, 4, 5]",
                    "[1, 2, 3, 4, 5]"
                ],
                "answer": 1,
                "explanation": "The condition x > 2 keeps only 3, 4 and 5."
            },
            {
                "id": "I-MCQ-027",
                "type": "mcq",
                "question": "Which SQL clause filters grouped records after a GROUP BY operation?",
                "options": [
                    "WHERE",
                    "ORDER BY",
                    "HAVING",
                    "LIMIT"
                ],
                "answer": 2,
                "explanation": "HAVING filters groups after aggregation, while WHERE filters individual rows before grouping."
            },
            {
                "id": "I-MCQ-028",
                "type": "mcq",
                "question": "What is the main purpose of a primary key in a relational database?",
                "options": [
                    "To store duplicate records",
                    "To uniquely identify each row in a table",
                    "To sort every table automatically",
                    "To encrypt database records"
                ],
                "answer": 1,
                "explanation": "A primary key uniquely identifies each row and cannot contain NULL values."
            },
            {
                "id": "I-MCQ-029",
                "type": "mcq",
                "question": "Which approach is most appropriate when processing a very large CSV file that may not fit into memory?",
                "options": [
                    "Load the entire file into one list",
                    "Read and process the file in chunks",
                    "Convert every row into a separate database",
                    "Duplicate the file before processing"
                ],
                "answer": 1,
                "explanation": "Chunk-based processing limits memory usage by handling manageable portions of the file."
            },
            {
                "id": "I-MCQ-030",
                "type": "mcq",
                "question": "What is the purpose of a database transaction?",
                "options": [
                    "To combine database operations into a unit that can be committed or rolled back",
                    "To permanently delete database tables",
                    "To convert Python files into SQL files",
                    "To automatically create duplicate records"
                ],
                "answer": 0,
                "explanation": "Transactions group database operations so they can be committed together or rolled back if necessary."
            }

        ],


        
        "coding": [
            {
                "id": "I-CODE-001",
                "type": "coding",
                "title": "Count Word Frequency",
                "question": "Write a function called word_frequency(text) that counts how many times each word appears in a sentence. Convert words to lowercase before counting. Return a dictionary.",
                "starter_code": "def word_frequency(text):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": "hello world hello",
                        "expected": {"hello": 2, "world": 1}
                    },
                    {
                        "input": "Python python DATA",
                        "expected": {"python": 2, "data": 1}
                    },
                    {
                        "input": "",
                        "expected": {}
                    }
                ],
                "max_points": 10,
                "explanation": "Split the text into words, convert each word to lowercase, and count occurrences using a dictionary."
            },
            {
                "id": "I-CODE-002",
                "type": "coding",
                "title": "Remove Duplicate Records",
                "question": "Write a function called remove_duplicates(records) that removes duplicate values from a list while preserving their original order.",
                "starter_code": "def remove_duplicates(records):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [1, 2, 2, 3, 1],
                        "expected": [1, 2, 3]
                    },
                    {
                        "input": ["A", "B", "A", "C"],
                        "expected": ["A", "B", "C"]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Track values already seen and append only new values to the result list."
            },
            {
                "id": "I-CODE-003",
                "type": "coding",
                "title": "Group Students by Department",
                "question": "Write a function called group_students(students) that groups student names by department. Each input item is a dictionary with name and department keys. Return a dictionary where each department maps to a list of student names.",
                "starter_code": "def group_students(students):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"name": "Ada", "department": "Computer Science"},
                            {"name": "John", "department": "Banking"},
                            {"name": "Mary", "department": "Computer Science"}
                        ],
                        "expected": {
                            "Computer Science": ["Ada", "Mary"],
                            "Banking": ["John"]
                        }
                    },
                    {
                        "input": [],
                        "expected": {}
                    }
                ],
                "max_points": 10,
                "explanation": "Loop through the student records and use each department as a dictionary key."
            },
            {
                "id": "I-CODE-004",
                "type": "coding",
                "title": "Find the Second Largest Number",
                "question": "Write a function called second_largest(numbers) that returns the second-largest distinct number in a list. Return None if fewer than two distinct numbers exist.",
                "starter_code": "def second_largest(numbers):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [10, 5, 8, 10, 3],
                        "expected": 8
                    },
                    {
                        "input": [4, 4, 4],
                        "expected": None
                    },
                    {
                        "input": [-5, -1, -3],
                        "expected": -3
                    }
                ],
                "max_points": 10,
                "explanation": "Find the distinct values and identify the second-largest one."
            },
            {
                "id": "I-CODE-005",
                "type": "coding",
                "title": "Calculate Department Salaries",
                "question": "Write a function called department_salary(employees) that calculates the total salary for each department. Each employee is a dictionary containing department and salary. Return a dictionary of department totals.",
                "starter_code": "def department_salary(employees):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"department": "IT", "salary": 50000},
                            {"department": "HR", "salary": 40000},
                            {"department": "IT", "salary": 30000}
                        ],
                        "expected": {"IT": 80000, "HR": 40000}
                    },
                    {
                        "input": [],
                        "expected": {}
                    }
                ],
                "max_points": 10,
                "explanation": "Use a dictionary to accumulate salary totals for each department."
            },

            
            {
                "id": "I-CODE-006",
                "type": "coding",
                "title": "Filter Active Users",
                "question": "Write a function called active_users(users) that receives a list of dictionaries. Each dictionary has a name and active key. Return the names of users whose active value is True, preserving their original order.",
                "starter_code": "def active_users(users):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"name": "Ada", "active": True},
                            {"name": "John", "active": False},
                            {"name": "Mary", "active": True}
                        ],
                        "expected": ["Ada", "Mary"]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Loop through the users and collect the names of records whose active value is True."
            },
            {
                "id": "I-CODE-007",
                "type": "coding",
                "title": "Sort Employees by Salary",
                "question": "Write a function called sort_employees(employees) that sorts a list of employee dictionaries by salary in ascending order. Return the sorted list.",
                "starter_code": "def sort_employees(employees):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"name": "Ada", "salary": 70000},
                            {"name": "John", "salary": 40000},
                            {"name": "Mary", "salary": 55000}
                        ],
                        "expected": [
                            {"name": "John", "salary": 40000},
                            {"name": "Mary", "salary": 55000},
                            {"name": "Ada", "salary": 70000}
                        ]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Use sorted() with a key function that returns each employee's salary."
            },
            {
                "id": "I-CODE-008",
                "type": "coding",
                "title": "Merge Two Dictionaries",
                "question": "Write a function called merge_counts(first, second) that combines two dictionaries containing item counts. If a key appears in both dictionaries, add its values. Return a new dictionary without changing the original dictionaries.",
                "starter_code": "def merge_counts(first, second):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"apple": 3, "orange": 2},
                            {"apple": 4, "banana": 5}
                        ],
                        "expected": {
                            "apple": 7,
                            "orange": 2,
                            "banana": 5
                        }
                    },
                    {
                        "input": [{}, {"rice": 10}],
                        "expected": {"rice": 10}
                    }
                ],
                "max_points": 10,
                "explanation": "Copy the first dictionary, then add values from the second dictionary, combining matching keys."
            },
            {
                "id": "I-CODE-009",
                "type": "coding",
                "title": "Validate Email Records",
                "question": "Write a function called valid_email_records(records) that receives a list of dictionaries containing an email key. Return a list of email addresses that contain exactly one @ symbol and have at least one dot after the @ symbol. Preserve the original order.",
                "starter_code": "def valid_email_records(records):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"email": "ada@example.com"},
                            {"email": "johnexample.com"},
                            {"email": "mary@test.org"},
                            {"email": "bad@@site.com"}
                        ],
                        "expected": ["ada@example.com", "mary@test.org"]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Check that each email has exactly one @ symbol and that a dot appears after it."
            },
            {
                "id": "I-CODE-010",
                "type": "coding",
                "title": "Calculate Monthly Sales",
                "question": "Write a function called monthly_sales(records) that receives a list of dictionaries containing month and amount keys. Return a dictionary containing the total sales amount for each month. Combine records with the same month.",
                "starter_code": "def monthly_sales(records):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"month": "January", "amount": 100},
                            {"month": "February", "amount": 200},
                            {"month": "January", "amount": 150}
                        ],
                        "expected": {
                            "January": 250,
                            "February": 200
                        }
                    },
                    {
                        "input": [],
                        "expected": {}
                    }
                ],
                "max_points": 10,
                "explanation": "Use a dictionary to accumulate the amount for each month."
            },

            
            {
                "id": "I-CODE-011",
                "type": "coding",
                "title": "Find Missing Number",
                "question": "Write a function called find_missing(numbers, n) that receives a list containing distinct integers from 1 to n, with exactly one number missing. Return the missing number.",
                "starter_code": "def find_missing(numbers, n):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [[1, 2, 4, 5], 5],
                        "expected": 3
                    },
                    {
                        "input": [[2, 3, 4, 5], 5],
                        "expected": 1
                    },
                    {
                        "input": [[1, 2, 3, 4], 5],
                        "expected": 5
                    }
                ],
                "max_points": 10,
                "explanation": "Compare the expected sum of numbers from 1 to n with the actual sum. Their difference is the missing number."
            },
            {
                "id": "I-CODE-012",
                "type": "coding",
                "title": "Flatten a Nested List",
                "question": "Write a function called flatten_list(items) that receives a list containing integers or nested lists of integers. Return a single flat list of integers in their original order. Nested lists may contain further nested lists.",
                "starter_code": "def flatten_list(items):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [1, [2, 3], [4, [5]]],
                        "expected": [1, 2, 3, 4, 5]
                    },
                    {
                        "input": [[1, 2], [], [3]],
                        "expected": [1, 2, 3]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Use recursion to process nested lists and append individual integers to the result."
            },
            {
                "id": "I-CODE-013",
                "type": "coding",
                "title": "Process Transaction Records",
                "question": "Write a function called transaction_summary(transactions) that receives a list of dictionaries. Each dictionary contains type and amount. Return a dictionary with total income, total expense, and balance. Treat type 'income' as money received and type 'expense' as money spent.",
                "starter_code": "def transaction_summary(transactions):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"type": "income", "amount": 1000},
                            {"type": "expense", "amount": 300},
                            {"type": "income", "amount": 500}
                        ],
                        "expected": {
                            "income": 1500,
                            "expense": 300,
                            "balance": 1200
                        }
                    },
                    {
                        "input": [],
                        "expected": {
                            "income": 0,
                            "expense": 0,
                            "balance": 0
                        }
                    }
                ],
                "max_points": 10,
                "explanation": "Accumulate income and expense separately, then subtract expenses from income to calculate the balance."
            },
            {
                "id": "I-CODE-014",
                "type": "coding",
                "title": "Find the Most Frequent Item",
                "question": "Write a function called most_frequent(items) that returns the item appearing most often in a list. If multiple items share the highest frequency, return the one that appears first. Return None for an empty list.",
                "starter_code": "def most_frequent(items):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": ["A", "B", "A", "C", "B", "A"],
                        "expected": "A"
                    },
                    {
                        "input": [1, 2, 2, 1],
                        "expected": 1
                    },
                    {
                        "input": [],
                        "expected": None
                    }
                ],
                "max_points": 10,
                "explanation": "Count item occurrences and select the item with the highest count, preserving the first item in a tie."
            },
            {
                "id": "I-CODE-015",
                "type": "coding",
                "title": "Validate and Transform CSV Records",
                "question": "Write a function called clean_records(records) that receives a list of dictionaries containing name and age. Remove records where name is empty or age is not a positive integer. Return the remaining records with names stripped of surrounding whitespace. Preserve their original order.",
                "starter_code": "def clean_records(records):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"name": " Ada ", "age": 22},
                            {"name": "", "age": 25},
                            {"name": "John", "age": 0},
                            {"name": " Mary ", "age": 19}
                        ],
                        "expected": [
                            {"name": "Ada", "age": 22},
                            {"name": "Mary", "age": 19}
                        ]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Validate each record, check that age is a positive integer, and strip whitespace from valid names."
            }

        ],

       
        "subjective": [
            {
                "id": "I-SUB-001",
                "type": "subjective",
                "title": "Explain Python Data Structures",
                "question": "Explain the differences between a list, tuple, set, and dictionary in Python. Give one practical situation where each would be useful.",
                "expected_concepts": [
                    "Lists are ordered and mutable",
                    "Tuples are ordered and immutable",
                    "Sets store unique elements",
                    "Dictionaries store key-value pairs",
                    "Relevant practical examples"
                ],
                "rubric": [
                    {"criterion": "Correct explanation of lists", "points": 2},
                    {"criterion": "Correct explanation of tuples", "points": 2},
                    {"criterion": "Correct explanation of sets", "points": 2},
                    {"criterion": "Correct explanation of dictionaries", "points": 2},
                    {"criterion": "Useful practical examples", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-002",
                "type": "subjective",
                "title": "Explain Exception Handling",
                "question": "What is exception handling in Python? Explain how try, except, else, and finally work together. Give a practical example involving a file operation.",
                "expected_concepts": [
                    "Meaning of an exception",
                    "Purpose of try",
                    "Purpose of except",
                    "Purpose of else",
                    "Purpose of finally",
                    "Practical file operation example"
                ],
                "rubric": [
                    {"criterion": "Explains exception handling", "points": 2},
                    {"criterion": "Explains try and except", "points": 3},
                    {"criterion": "Explains else and finally", "points": 3},
                    {"criterion": "Provides a relevant example", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-003",
                "type": "subjective",
                "title": "Explain Object-Oriented Programming",
                "question": "What is object-oriented programming (OOP)? Explain classes, objects, inheritance, and encapsulation using a practical student management system as an example.",
                "expected_concepts": [
                    "Definition of OOP",
                    "Class as a blueprint",
                    "Object as an instance of a class",
                    "Inheritance and code reuse",
                    "Encapsulation and controlled access",
                    "Student management example"
                ],
                "rubric": [
                    {"criterion": "Explains OOP and classes", "points": 2},
                    {"criterion": "Explains objects", "points": 2},
                    {"criterion": "Explains inheritance", "points": 2},
                    {"criterion": "Explains encapsulation", "points": 2},
                    {"criterion": "Provides a relevant example", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-004",
                "type": "subjective",
                "title": "Describe a Data Processing Pipeline",
                "question": "A company receives daily customer records from CSV files. Explain the steps you would follow to read the records, validate the data, clean incorrect values, transform the records, and store the results in a database.",
                "expected_concepts": [
                    "Read CSV data",
                    "Validate required fields and data types",
                    "Handle missing or invalid values",
                    "Transform and standardize records",
                    "Store processed data in a database",
                    "Handle errors and maintain data quality"
                ],
                "rubric": [
                    {"criterion": "Explains reading CSV data", "points": 1},
                    {"criterion": "Explains data validation", "points": 2},
                    {"criterion": "Explains data cleaning", "points": 2},
                    {"criterion": "Explains data transformation", "points": 2},
                    {"criterion": "Explains database storage", "points": 2},
                    {"criterion": "Mentions error handling or data quality", "points": 1}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-005",
                "type": "subjective",
                "title": "Explain SQL Joins",
                "question": "What is a SQL JOIN? Explain the difference between INNER JOIN and LEFT JOIN. Use two related tables, such as students and departments, to illustrate your answer.",
                "expected_concepts": [
                    "Meaning of a SQL JOIN",
                    "INNER JOIN returns matching records",
                    "LEFT JOIN returns all left-table records",
                    "Unmatched right-table values may appear as NULL",
                    "Relevant example using related tables"
                ],
                "rubric": [
                    {"criterion": "Explains SQL JOIN", "points": 2},
                    {"criterion": "Explains INNER JOIN", "points": 2},
                    {"criterion": "Explains LEFT JOIN", "points": 2},
                    {"criterion": "Explains unmatched records and NULL", "points": 2},
                    {"criterion": "Provides a relevant example", "points": 2}
                ],
                "max_points": 10
            },

            
            {
                "id": "I-SUB-006",
                "type": "subjective",
                "title": "Explain Python Decorators",
                "question": "What is a decorator in Python? Explain how decorators work and describe one practical situation where you might use one in an application.",
                "expected_concepts": [
                    "A decorator modifies or extends a function's behaviour",
                    "A decorator accepts a function and returns a function or callable",
                    "Use of the @decorator syntax",
                    "Practical examples such as logging, authentication, or timing"
                ],
                "rubric": [
                    {"criterion": "Defines a decorator correctly", "points": 3},
                    {"criterion": "Explains how it works", "points": 3},
                    {"criterion": "Explains decorator syntax", "points": 2},
                    {"criterion": "Provides a practical example", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-007",
                "type": "subjective",
                "title": "Explain API Integration",
                "question": "What is an API? Explain how a Python application can send an HTTP request to an external API, receive JSON data, handle errors, and use the returned information.",
                "expected_concepts": [
                    "Meaning of an API",
                    "HTTP requests such as GET and POST",
                    "Receiving and parsing JSON responses",
                    "HTTP status codes and error handling",
                    "Using returned data in an application"
                ],
                "rubric": [
                    {"criterion": "Explains what an API is", "points": 2},
                    {"criterion": "Explains HTTP requests", "points": 2},
                    {"criterion": "Explains JSON response handling", "points": 2},
                    {"criterion": "Explains error handling", "points": 2},
                    {"criterion": "Provides a practical application", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-008",
                "type": "subjective",
                "title": "Explain Database Normalization",
                "question": "What is database normalization? Explain why it is important and describe how separating students and department information into related tables can reduce data duplication.",
                "expected_concepts": [
                    "Definition of database normalization",
                    "Reduction of unnecessary data duplication",
                    "Improved data consistency",
                    "Use of primary and foreign keys",
                    "Related students and departments tables"
                ],
                "rubric": [
                    {"criterion": "Defines normalization", "points": 2},
                    {"criterion": "Explains reduction of duplication", "points": 2},
                    {"criterion": "Explains data consistency", "points": 2},
                    {"criterion": "Explains primary and foreign keys", "points": 2},
                    {"criterion": "Provides a relevant table example", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-009",
                "type": "subjective",
                "title": "Explain Debugging and Testing",
                "question": "A Python program works with small datasets but produces incorrect results with larger datasets. Explain how you would investigate the problem, identify the cause, fix it, and test your solution.",
                "expected_concepts": [
                    "Reproduce the problem",
                    "Inspect input data and output",
                    "Use debugging tools or logging",
                    "Check algorithms and edge cases",
                    "Fix the identified problem",
                    "Run tests with small and large datasets"
                ],
                "rubric": [
                    {"criterion": "Explains reproducing and investigating the problem", "points": 2},
                    {"criterion": "Explains debugging or logging", "points": 2},
                    {"criterion": "Explains checking algorithms and edge cases", "points": 2},
                    {"criterion": "Explains implementing a fix", "points": 2},
                    {"criterion": "Explains testing the solution", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-010",
                "type": "subjective",
                "title": "Explain Data Validation and Cleaning",
                "question": "You receive a dataset containing missing names, negative ages, duplicate customer IDs, and inconsistent date formats. Explain how you would identify and handle these problems before storing the data.",
                "expected_concepts": [
                    "Identify missing values",
                    "Validate age ranges",
                    "Detect duplicate customer IDs",
                    "Standardize date formats",
                    "Decide whether to reject, correct, or remove invalid records",
                    "Preserve data quality"
                ],
                "rubric": [
                    {"criterion": "Handles missing values", "points": 2},
                    {"criterion": "Validates ages", "points": 2},
                    {"criterion": "Detects duplicate IDs", "points": 2},
                    {"criterion": "Standardizes dates", "points": 2},
                    {"criterion": "Explains handling invalid records", "points": 2}
                ],
                "max_points": 10
            },

            
            {
                "id": "I-SUB-011",
                "type": "subjective",
                "title": "Explain Python Memory Management",
                "question": "Explain how Python manages memory. What are references, garbage collection, and why can unnecessary references cause memory usage to grow?",
                "expected_concepts": [
                    "Python manages objects in memory",
                    "Variables hold references to objects",
                    "Reference counting helps track object usage",
                    "Garbage collection can remove unreachable reference cycles",
                    "Unnecessary retained references can prevent objects from being released"
                ],
                "rubric": [
                    {"criterion": "Explains Python objects and memory", "points": 2},
                    {"criterion": "Explains references", "points": 2},
                    {"criterion": "Explains reference counting", "points": 2},
                    {"criterion": "Explains garbage collection", "points": 2},
                    {"criterion": "Explains unnecessary retained references", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-012",
                "type": "subjective",
                "title": "Explain REST API Methods",
                "question": "Explain the differences between HTTP GET, POST, PUT, PATCH, and DELETE methods. Give an example of how each could be used in a student management API.",
                "expected_concepts": [
                    "GET retrieves resources",
                    "POST creates resources",
                    "PUT replaces a resource",
                    "PATCH partially updates a resource",
                    "DELETE removes a resource",
                    "Relevant student management examples"
                ],
                "rubric": [
                    {"criterion": "Explains GET and its example", "points": 2},
                    {"criterion": "Explains POST and its example", "points": 2},
                    {"criterion": "Explains PUT and PATCH", "points": 3},
                    {"criterion": "Explains DELETE and its example", "points": 2},
                    {"criterion": "Uses relevant examples", "points": 1}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-013",
                "type": "subjective",
                "title": "Explain Algorithm Efficiency",
                "question": "What is time complexity? Explain the differences between O(1), O(n), O(log n), and O(n²). Give a practical example of each.",
                "expected_concepts": [
                    "Meaning of time complexity",
                    "O(1) constant time",
                    "O(n) linear time",
                    "O(log n) logarithmic time",
                    "O(n²) quadratic time",
                    "Practical examples"
                ],
                "rubric": [
                    {"criterion": "Defines time complexity", "points": 2},
                    {"criterion": "Explains O(1) and O(n)", "points": 2},
                    {"criterion": "Explains O(log n)", "points": 2},
                    {"criterion": "Explains O(n²)", "points": 2},
                    {"criterion": "Provides appropriate examples", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-014",
                "type": "subjective",
                "title": "Explain Database Indexing",
                "question": "What is a database index? Explain how indexing can improve query performance, describe one possible disadvantage, and give an example involving a customer database.",
                "expected_concepts": [
                    "An index is a data structure used to speed up data retrieval",
                    "Indexes can reduce the need to scan every row",
                    "Indexes consume storage space",
                    "Indexes can slow down writes because they need maintenance",
                    "Example of indexing a customer lookup field"
                ],
                "rubric": [
                    {"criterion": "Defines database indexing", "points": 2},
                    {"criterion": "Explains query performance benefits", "points": 2},
                    {"criterion": "Explains a disadvantage", "points": 2},
                    {"criterion": "Explains index maintenance", "points": 2},
                    {"criterion": "Provides a practical example", "points": 2}
                ],
                "max_points": 10
            },
            {
                "id": "I-SUB-015",
                "type": "subjective",
                "title": "Explain ETL and Data Pipelines",
                "question": "What does ETL mean in Data Engineering? Explain Extract, Transform, and Load using an example of collecting sales records from CSV files, cleaning them, and storing them in a database. Mention one challenge that could occur during the process.",
                "expected_concepts": [
                    "ETL means Extract, Transform, Load",
                    "Extract obtains data from a source",
                    "Transform cleans and changes data into the required format",
                    "Load stores processed data in a destination",
                    "Relevant CSV and database example",
                    "A realistic pipeline challenge"
                ],
                "rubric": [
                    {"criterion": "Defines ETL", "points": 1},
                    {"criterion": "Explains Extract", "points": 2},
                    {"criterion": "Explains Transform", "points": 2},
                    {"criterion": "Explains Load", "points": 2},
                    {"criterion": "Provides a practical example", "points": 2},
                    {"criterion": "Identifies a realistic challenge", "points": 1}
                ],
                "max_points": 10
            }

        ]

    },

    "advanced": {
       
        "mcq": [
            {
                "id": "A-MCQ-001",
                "type": "mcq",
                "question": "What is the average time complexity of looking up a key in a Python dictionary, and what is its worst-case complexity?",
                "options": [
                    "Average O(n), worst O(1)",
                    "Average O(1), worst O(n)",
                    "Average O(log n), worst O(n)",
                    "Average O(n²), worst O(log n)"
                ],
                "answer": 1,
                "explanation": "Python dictionary lookup is O(1) on average, while collisions can lead to O(n) worst-case behaviour."
            },
            {
                "id": "A-MCQ-002",
                "type": "mcq",
                "question": "What is the main advantage of using a generator when processing a very large dataset?",
                "options": [
                    "It automatically sorts the dataset",
                    "It stores every result permanently",
                    "It produces values lazily, reducing memory usage",
                    "It converts all values into strings"
                ],
                "answer": 2,
                "explanation": "Generators produce values as needed instead of storing the entire result in memory."
            },
            {
                "id": "A-MCQ-003",
                "type": "mcq",
                "question": "Which Python feature is commonly used to ensure a file is closed even when an exception occurs?",
                "options": [
                    "A global variable",
                    "A with statement",
                    "A while loop",
                    "A lambda function"
                ],
                "answer": 1,
                "explanation": "The with statement uses a context manager to handle resource cleanup, including closing files."
            },
            {
                "id": "A-MCQ-004",
                "type": "mcq",
                "question": "What is the time complexity of binary search on a sorted list of n elements?",
                "options": [
                    "O(n²)",
                    "O(n)",
                    "O(log n)",
                    "O(1)"
                ],
                "answer": 2,
                "explanation": "Binary search halves the search space at each step, giving logarithmic time complexity."
            },
            {
                "id": "A-MCQ-005",
                "type": "mcq",
                "question": "In Python, what does the Global Interpreter Lock (GIL) traditionally restrict in standard CPython builds?",
                "options": [
                    "Multiple threads executing Python bytecode simultaneously",
                    "Multiple processes running on one computer",
                    "Reading files from different directories",
                    "Creating more than one Python class"
                ],
                "answer": 0,
                "explanation": "In traditional GIL-enabled CPython builds, only one thread executes Python bytecode at a time. Some newer free-threaded builds have different behaviour."
            },
            {
                "id": "A-MCQ-006",
                "type": "mcq",
                "question": "Which database index is generally most useful for efficiently locating records by an exact value in a column?",
                "options": [
                    "A hash index",
                    "A text file",
                    "A temporary variable",
                    "A Python list"
                ],
                "answer": 0,
                "explanation": "Hash indexes can support efficient equality lookups, although their support and capabilities depend on the database system."
            },
            {
                "id": "A-MCQ-007",
                "type": "mcq",
                "question": "What is the main purpose of a database transaction's rollback operation?",
                "options": [
                    "To permanently save all changes",
                    "To undo uncommitted changes",
                    "To create a new database table",
                    "To sort database records"
                ],
                "answer": 1,
                "explanation": "ROLLBACK cancels changes made within a transaction that has not been committed."
            },
            {
                "id": "A-MCQ-008",
                "type": "mcq",
                "question": "Which approach is most suitable for processing a dataset that is too large to fit into memory?",
                "options": [
                    "Load every record into a single Python list",
                    "Read the dataset in manageable chunks",
                    "Create multiple copies of the dataset",
                    "Convert the entire dataset into one string"
                ],
                "answer": 1,
                "explanation": "Chunk processing handles manageable portions of data and helps control memory consumption."
            },
            {
                "id": "A-MCQ-009",
                "type": "mcq",
                "question": "What does idempotency mean in a data pipeline?",
                "options": [
                    "Every execution must create duplicate records",
                    "Repeating the same operation produces the same intended result without additional unintended effects",
                    "A pipeline can only run once",
                    "All records must be stored as strings"
                ],
                "answer": 1,
                "explanation": "An idempotent operation can be safely retried without creating unintended duplicate effects."
            },
            {
                "id": "A-MCQ-010",
                "type": "mcq",
                "question": "Which SQL window function assigns a sequential rank to rows within a partition, with no gaps between rank values for tied rows?",
                "options": [
                    "ROW_NUMBER()",
                    "RANK()",
                    "DENSE_RANK()",
                    "COUNT()"
                ],
                "answer": 2,
                "explanation": "DENSE_RANK() assigns equal ranks to ties and does not leave gaps in subsequent rank values."
            },

            
            {
                "id": "A-MCQ-011",
                "type": "mcq",
                "question": "What is the main difference between multiprocessing and multithreading in Python?",
                "options": [
                    "Multiprocessing uses separate processes, while multithreading uses multiple threads within a process",
                    "Multithreading always uses more memory than multiprocessing",
                    "Multiprocessing can only execute one task",
                    "There is no difference between them"
                ],
                "answer": 0,
                "explanation": "Multiprocessing uses separate processes with separate memory spaces, while threads share a process's memory."
            },
            {
                "id": "A-MCQ-012",
                "type": "mcq",
                "question": "Which algorithmic technique is most suitable for finding the shortest paths from one source node in a weighted graph with non-negative edge weights?",
                "options": [
                    "Bubble sort",
                    "Dijkstra's algorithm",
                    "Binary search",
                    "Linear search"
                ],
                "answer": 1,
                "explanation": "Dijkstra's algorithm finds shortest paths from a source when edge weights are non-negative."
            },
            {
                "id": "A-MCQ-013",
                "type": "mcq",
                "question": "What is the main purpose of a Python context manager's __enter__() and __exit__() methods?",
                "options": [
                    "To define how an object is sorted",
                    "To manage setup and cleanup around a with statement",
                    "To convert objects into dictionaries",
                    "To execute a function recursively"
                ],
                "answer": 1,
                "explanation": "__enter__() handles entry into the context and __exit__() handles cleanup when leaving it."
            },
            {
                "id": "A-MCQ-014",
                "type": "mcq",
                "question": "What is the primary purpose of database query EXPLAIN tools?",
                "options": [
                    "To delete slow queries",
                    "To inspect the query execution plan",
                    "To encrypt database tables",
                    "To automatically remove duplicate records"
                ],
                "answer": 1,
                "explanation": "EXPLAIN tools show how a database plans to execute a query, helping developers identify performance issues."
            },
            {
                "id": "A-MCQ-015",
                "type": "mcq",
                "question": "Which data structure is most appropriate for efficiently implementing a priority queue in Python?",
                "options": [
                    "collections.deque",
                    "heapq",
                    "set",
                    "str"
                ],
                "answer": 1,
                "explanation": "The heapq module provides a binary heap implementation suitable for priority queues."
            },
            {
                "id": "A-MCQ-016",
                "type": "mcq",
                "question": "In distributed data processing, what does partitioning a dataset mean?",
                "options": [
                    "Deleting records that are not needed",
                    "Dividing data into smaller sections for storage or processing",
                    "Converting every record into a Python object",
                    "Combining all records into one file"
                ],
                "answer": 1,
                "explanation": "Partitioning divides a dataset into smaller sections, which can improve parallel processing and data management."
            },
            {
                "id": "A-MCQ-017",
                "type": "mcq",
                "question": "What is the main purpose of a message queue in a distributed system?",
                "options": [
                    "To allow components to communicate asynchronously",
                    "To replace every database table",
                    "To guarantee that all messages are processed instantly",
                    "To convert messages into Python classes"
                ],
                "answer": 0,
                "explanation": "Message queues decouple producers and consumers, allowing asynchronous communication and buffering."
            },
            {
                "id": "A-MCQ-018",
                "type": "mcq",
                "question": "Which pandas operation is commonly used to aggregate records by one or more columns?",
                "options": [
                    "groupby()",
                    "append()",
                    "rename()",
                    "astype()"
                ],
                "answer": 0,
                "explanation": "groupby() groups rows by selected columns so aggregation operations can be applied."
            },
            {
                "id": "A-MCQ-019",
                "type": "mcq",
                "question": "What is a database deadlock?",
                "options": [
                    "A situation where transactions wait indefinitely for resources held by one another",
                    "A database table containing no records",
                    "A successful database backup",
                    "A query that returns one row"
                ],
                "answer": 0,
                "explanation": "A deadlock occurs when transactions form a cycle of resource dependencies and cannot proceed without intervention."
            },
            {
                "id": "A-MCQ-020",
                "type": "mcq",
                "question": "What is the main purpose of a watermark in stream processing?",
                "options": [
                    "To encrypt incoming events",
                    "To estimate event-time progress and help handle late-arriving data",
                    "To permanently delete old database tables",
                    "To convert streaming data into images"
                ],
                "answer": 1,
                "explanation": "Watermarks indicate progress in event time and help stream processors decide how to handle late events."
            },

            
            {
                "id": "A-MCQ-021",
                "type": "mcq",
                "question": "What is the main advantage of using Apache Parquet for analytical data storage?",
                "options": [
                    "It stores all data as plain text",
                    "It is a columnar format that supports efficient analytical queries and compression",
                    "It can only store Python objects",
                    "It prevents data from being partitioned"
                ],
                "answer": 1,
                "explanation": "Parquet stores data by column, allowing analytical systems to read selected columns efficiently and use compression."
            },
            {
                "id": "A-MCQ-022",
                "type": "mcq",
                "question": "What does ACID stand for in database transactions?",
                "options": [
                    "Accuracy, Consistency, Integration, Distribution",
                    "Atomicity, Consistency, Isolation, Durability",
                    "Access, Control, Indexing, Data",
                    "Atomicity, Connectivity, Integration, Durability"
                ],
                "answer": 1,
                "explanation": "ACID describes four transaction properties: Atomicity, Consistency, Isolation, and Durability."
            },
            {
                "id": "A-MCQ-023",
                "type": "mcq",
                "question": "Which Python feature allows a function to remember variables from its enclosing scope even after that enclosing function has returned?",
                "options": [
                    "A closure",
                    "A generator",
                    "A class attribute",
                    "A context manager"
                ],
                "answer": 0,
                "explanation": "A closure retains access to variables from its enclosing lexical scope."
            },
            {
                "id": "A-MCQ-024",
                "type": "mcq",
                "question": "What is the main purpose of a database composite index?",
                "options": [
                    "To index multiple columns together for queries using those columns",
                    "To create multiple databases automatically",
                    "To remove all duplicate records",
                    "To convert database tables into CSV files"
                ],
                "answer": 0,
                "explanation": "A composite index covers multiple columns and can improve queries that filter or sort using suitable leading columns."
            },
            {
                "id": "A-MCQ-025",
                "type": "mcq",
                "question": "In an ETL pipeline, what is the purpose of a staging area?",
                "options": [
                    "To permanently delete raw data",
                    "To temporarily hold extracted data before further processing or loading",
                    "To replace the production database",
                    "To execute Python code without testing"
                ],
                "answer": 1,
                "explanation": "A staging area temporarily stores extracted data so it can be validated, transformed, and prepared for loading."
            },
            {
                "id": "A-MCQ-026",
                "type": "mcq",
                "question": "Which strategy is commonly used to make a batch data pipeline safe to retry?",
                "options": [
                    "Insert every record again without checking",
                    "Use idempotent writes or deduplication based on stable record identifiers",
                    "Disable all error handling",
                    "Delete the source data before processing"
                ],
                "answer": 1,
                "explanation": "Idempotent writes and stable identifiers help prevent duplicate effects when a pipeline is retried."
            },
            {
                "id": "A-MCQ-027",
                "type": "mcq",
                "question": "What is the main purpose of a foreign key in a relational database?",
                "options": [
                    "To encrypt a database column",
                    "To enforce a relationship with a key in another or the same table",
                    "To automatically sort records",
                    "To increase the size of a database table"
                ],
                "answer": 1,
                "explanation": "A foreign key enforces referential integrity by referencing a candidate key, commonly a primary key, in a related table."
            },
            {
                "id": "A-MCQ-028",
                "type": "mcq",
                "question": "What is the main benefit of using asynchronous I/O for network-heavy Python applications?",
                "options": [
                    "It makes every CPU calculation run in parallel",
                    "It allows other tasks to progress while an operation waits for I/O",
                    "It removes the need for error handling",
                    "It automatically converts synchronous code into SQL"
                ],
                "answer": 1,
                "explanation": "Asynchronous I/O allows an application to work on other tasks while waiting for network or other I/O operations."
            },
            {
                "id": "A-MCQ-029",
                "type": "mcq",
                "question": "What does schema evolution mean in data engineering?",
                "options": [
                    "Changing a dataset's structure over time while managing compatibility",
                    "Deleting every column from a dataset",
                    "Sorting rows alphabetically",
                    "Converting all database values into integers"
                ],
                "answer": 0,
                "explanation": "Schema evolution manages changes such as adding, removing, or modifying fields as data systems develop."
            },
            {
                "id": "A-MCQ-030",
                "type": "mcq",
                "question": "Which approach is generally best for handling sensitive database credentials in a deployed Python application?",
                "options": [
                    "Write passwords directly into source code",
                    "Publish credentials in a public repository",
                    "Use environment variables or a dedicated secrets manager",
                    "Store passwords in application log messages"
                ],
                "answer": 2,
                "explanation": "Environment variables or secrets managers keep credentials out of source code and support safer configuration."
            }


        ],

        
        "coding": [
            {
                "id": "A-CODE-001",
                "type": "coding",
                "title": "Find the Top K Frequent Items",
                "question": "Write a function called top_k_frequent(items, k) that returns the k most frequent items in a list. If two items have the same frequency, the item that appears first in the original list must come first in the result. Return at most k items.",
                "starter_code": "def top_k_frequent(items, k):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [["A", "B", "A", "C", "B", "A"], 2],
                        "expected": ["A", "B"]
                    },
                    {
                        "input": [[1, 2, 2, 1, 3], 2],
                        "expected": [1, 2]
                    },
                    {
                        "input": [["A", "B"], 5],
                        "expected": ["A", "B"]
                    }
                ],
                "max_points": 10,
                "explanation": "Count each item's frequency and remember its first position. Sort by descending frequency and then ascending first position."
            },
            {
                "id": "A-CODE-002",
                "type": "coding",
                "title": "Merge Overlapping Intervals",
                "question": "Write a function called merge_intervals(intervals) that receives a list of intervals represented as [start, end]. Merge all overlapping intervals and return the merged intervals sorted by start value.",
                "starter_code": "def merge_intervals(intervals):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [[1, 3], [2, 6], [8, 10], [9, 12]],
                        "expected": [[1, 6], [8, 12]]
                    },
                    {
                        "input": [[1, 2], [3, 4]],
                        "expected": [[1, 2], [3, 4]]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Sort intervals by their start values, then compare each interval with the last merged interval."
            },
            {
                "id": "A-CODE-003",
                "type": "coding",
                "title": "Calculate a Running Total",
                "question": "Write a function called running_total(values) that receives a list of numbers and returns a new list where each element is the cumulative sum up to that position.",
                "starter_code": "def running_total(values):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [2, 3, 5, 1],
                        "expected": [2, 5, 10, 11]
                    },
                    {
                        "input": [10, -2, 4],
                        "expected": [10, 8, 12]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Maintain a running sum as you loop through the numbers and append each cumulative result."
            },
            {
                "id": "A-CODE-004",
                "type": "coding",
                "title": "Validate Nested JSON Records",
                "question": "Write a function called validate_records(records) that receives a list of dictionaries. Each record must contain a non-empty string id, a non-empty string name, and a numeric amount that is not a boolean. Return a list containing only valid records, preserving their original order.",
                "starter_code": "def validate_records(records):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"id": "101", "name": "Ada", "amount": 200},
                            {"id": "", "name": "John", "amount": 100},
                            {"id": "103", "name": "Mary", "amount": 50.5},
                            {"id": "104", "name": "Paul", "amount": True},
                            {"id": "105", "name": "", "amount": 80}
                        ],
                        "expected": [
                            {"id": "101", "name": "Ada", "amount": 200},
                            {"id": "103", "name": "Mary", "amount": 50.5}
                        ]
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Check required fields, verify their types, and reject boolean values even though bool is a subclass of int in Python."
            },
            {
                "id": "A-CODE-005",
                "type": "coding",
                "title": "Find Duplicate Transaction IDs",
                "question": "Write a function called duplicate_ids(transactions) that receives a list of dictionaries containing an id field. Return a list of IDs that appear more than once, with each duplicate ID appearing only once in the result. Preserve the order in which each ID becomes a duplicate.",
                "starter_code": "def duplicate_ids(transactions):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"id": "T1"},
                            {"id": "T2"},
                            {"id": "T1"},
                            {"id": "T3"},
                            {"id": "T2"},
                            {"id": "T1"}
                        ],
                        "expected": ["T1", "T2"]
                    },
                    {
                        "input": [{"id": "A"}, {"id": "B"}],
                        "expected": []
                    },
                    {
                        "input": [],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Track IDs already seen and IDs already reported as duplicates using sets."
            },
            
            {
                "id": "A-CODE-006",
                "type": "coding",
                "title": "Group Transactions by Customer",
                "question": "Write a function called group_transactions(transactions) that receives a list of dictionaries. Each dictionary contains customer_id and amount. Return a dictionary where each customer_id maps to the sum of their transaction amounts.",
                "starter_code": "def group_transactions(transactions):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"customer_id": "C1", "amount": 100},
                            {"customer_id": "C2", "amount": 50},
                            {"customer_id": "C1", "amount": 75},
                            {"customer_id": "C2", "amount": 25}
                        ],
                        "expected": {"C1": 175, "C2": 75}
                    },
                    {
                        "input": [
                            {"customer_id": "C3", "amount": 40}
                        ],
                        "expected": {"C3": 40}
                    },
                    {
                        "input": [],
                        "expected": {}
                    }
                ],
                "max_points": 10,
                "explanation": "Use a dictionary to accumulate transaction amounts for each customer."
            },
            {
                "id": "A-CODE-007",
                "type": "coding",
                "title": "Find the First Non-Repeating Character",
                "question": "Write a function called first_unique(text) that returns the first character that appears exactly once in a string. Return None if every character repeats or the string is empty. Treat uppercase and lowercase characters as different.",
                "starter_code": "def first_unique(text):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": "swiss",
                        "expected": "w"
                    },
                    {
                        "input": "aabbcc",
                        "expected": None
                    },
                    {
                        "input": "aAb",
                        "expected": "A"
                    },
                    {
                        "input": "",
                        "expected": None
                    }
                ],
                "max_points": 10,
                "explanation": "Count character frequencies, then scan the original string to find the first character with frequency one."
            },
            {
                "id": "A-CODE-008",
                "type": "coding",
                "title": "Process Data in Batches",
                "question": "Write a function called split_batches(records, batch_size) that divides a list of records into smaller lists of at most batch_size items. Preserve the original order. If batch_size is zero or negative, return an empty list.",
                "starter_code": "def split_batches(records, batch_size):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [[1, 2, 3, 4, 5], 2],
                        "expected": [[1, 2], [3, 4], [5]]
                    },
                    {
                        "input": [["A", "B", "C"], 3],
                        "expected": [["A", "B", "C"]]
                    },
                    {
                        "input": [[1, 2], 0],
                        "expected": []
                    },
                    {
                        "input": [[], 2],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Use slicing or a loop to divide records into consecutive batches without changing their order."
            },
            {
                "id": "A-CODE-009",
                "type": "coding",
                "title": "Find Missing Sequence Numbers",
                "question": "Write a function called missing_numbers(numbers, start, end) that returns all integers missing from the inclusive range start to end. Return the missing numbers in ascending order.",
                "starter_code": "def missing_numbers(numbers, start, end):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [[1, 2, 5, 7], 1, 7],
                        "expected": [3, 4, 6]
                    },
                    {
                        "input": [[3, 4, 5], 3, 5],
                        "expected": []
                    },
                    {
                        "input": [[], 2, 4],
                        "expected": [2, 3, 4]
                    },
                    {
                        "input": [[1, 2, 3], 5, 3],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Compare the expected integer range with the values present in the input, using a set for efficient membership checks."
            },
            {
                "id": "A-CODE-010",
                "type": "coding",
                "title": "Calculate Daily Sales Summary",
                "question": "Write a function called daily_sales(transactions) that receives dictionaries containing date and amount. Return a dictionary mapping each date to the total amount recorded on that date. Preserve the order in which dates first appear.",
                "starter_code": "def daily_sales(transactions):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"date": "2026-01-01", "amount": 100},
                            {"date": "2026-01-02", "amount": 50},
                            {"date": "2026-01-01", "amount": 75},
                            {"date": "2026-01-02", "amount": 25}
                        ],
                        "expected": {
                            "2026-01-01": 175,
                            "2026-01-02": 75
                        }
                    },
                    {
                        "input": [
                            {"date": "2026-02-01", "amount": 300}
                        ],
                        "expected": {
                            "2026-02-01": 300
                        }
                    },
                    {
                        "input": [],
                        "expected": {}
                    }
                ],
                "max_points": 10,
                "explanation": "Group transactions by date and accumulate the amount for each date."
            },

            
            {
                "id": "A-CODE-011",
                "type": "coding",
                "title": "Implement a Retry Mechanism",
                "question": "Write a function called retry_operation(results, max_attempts) that receives a list of Boolean results representing successive attempts. Return the number of the first successful attempt, using 1-based numbering. Only examine the first max_attempts results. Return None if no attempt succeeds or max_attempts is not positive.",
                "starter_code": "def retry_operation(results, max_attempts):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [[False, False, True, True], 3],
                        "expected": 3
                    },
                    {
                        "input": [[False, False, False], 5],
                        "expected": None
                    },
                    {
                        "input": [[True, False], 2],
                        "expected": 1
                    },
                    {
                        "input": [[True], 0],
                        "expected": None
                    }
                ],
                "max_points": 10,
                "explanation": "Loop through only the permitted attempts and return the first successful position."
            },
            {
                "id": "A-CODE-012",
                "type": "coding",
                "title": "Calculate Moving Averages",
                "question": "Write a function called moving_average(values, window_size) that returns the average of each consecutive window of the given size. If window_size is not positive or is larger than the number of values, return an empty list.",
                "starter_code": "def moving_average(values, window_size):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [[2, 4, 6, 8, 10], 3],
                        "expected": [4.0, 6.0, 8.0]
                    },
                    {
                        "input": [[5, 10, 15], 1],
                        "expected": [5.0, 10.0, 15.0]
                    },
                    {
                        "input": [[1, 2], 3],
                        "expected": []
                    },
                    {
                        "input": [[1, 2], 0],
                        "expected": []
                    }
                ],
                "max_points": 10,
                "explanation": "Calculate each consecutive window's sum and divide by the window size. A running sum can improve efficiency."
            },
            {
                "id": "A-CODE-013",
                "type": "coding",
                "title": "Remove Duplicate Records",
                "question": "Write a function called deduplicate_records(records) that receives dictionaries containing an id field. Return a new list containing only the first record for each distinct id, preserving the original order. Do not modify the input list.",
                "starter_code": "def deduplicate_records(records):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"id": 1, "name": "Ada"},
                            {"id": 2, "name": "John"},
                            {"id": 1, "name": "Ada Updated"},
                            {"id": 3, "name": "Mary"}
                        ],
                        "expected": [
                            {"id": 1, "name": "Ada"},
                            {"id": 2, "name": "John"},
                            {"id": 3, "name": "Mary"}
                        ]
                    },
                    {
                        "input": [],
                        "expected": []
                    },
                    {
                        "input": [
                            {"id": "A", "amount": 10},
                            {"id": "A", "amount": 20}
                        ],
                        "expected": [
                            {"id": "A", "amount": 10}
                        ]
                    }
                ],
                "max_points": 10,
                "explanation": "Use a set to track previously encountered IDs and append only the first occurrence."
            },
            {
                "id": "A-CODE-014",
                "type": "coding",
                "title": "Find the Longest Consecutive Sequence",
                "question": "Write a function called longest_consecutive(numbers) that returns the length of the longest sequence of consecutive integer values, regardless of their original order. Duplicate values must not increase the sequence length. Return 0 for an empty list.",
                "starter_code": "def longest_consecutive(numbers):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [100, 4, 200, 1, 3, 2],
                        "expected": 4
                    },
                    {
                        "input": [1, 2, 2, 3, 4],
                        "expected": 4
                    },
                    {
                        "input": [10, 30, 50],
                        "expected": 1
                    },
                    {
                        "input": [],
                        "expected": 0
                    }
                ],
                "max_points": 10,
                "explanation": "Use a set and start counting only at values that have no preceding consecutive value. This supports an average O(n) solution."
            },
            {
                "id": "A-CODE-015",
                "type": "coding",
                "title": "Validate and Summarize Sensor Readings",
                "question": "Write a function called sensor_summary(readings) that receives a list of dictionaries. Each valid reading must have a non-empty string sensor_id and a numeric value that is not a Boolean. Return a dictionary containing valid_count, invalid_count, and average_value. If there are no valid readings, average_value must be None.",
                "starter_code": "def sensor_summary(readings):\n    # Write your solution here\n    pass",
                "test_cases": [
                    {
                        "input": [
                            {"sensor_id": "S1", "value": 10},
                            {"sensor_id": "S2", "value": 20},
                            {"sensor_id": "", "value": 30},
                            {"sensor_id": "S3", "value": True},
                            {"sensor_id": "S4", "value": 30.0}
                        ],
                        "expected": {
                            "valid_count": 3,
                            "invalid_count": 2,
                            "average_value": 20.0
                        }
                    },
                    {
                        "input": [
                            {"sensor_id": "", "value": 10},
                            {"sensor_id": "S2", "value": False}
                        ],
                        "expected": {
                            "valid_count": 0,
                            "invalid_count": 2,
                            "average_value": None
                        }
                    },
                    {
                        "input": [],
                        "expected": {
                            "valid_count": 0,
                            "invalid_count": 0,
                            "average_value": None
                        }
                    }
                ],
                "max_points": 10,
                "explanation": "Validate each record, count valid and invalid readings, then calculate the average using only valid numeric values."
            }

        ],



       
        
        "subjective": [
            {
                "id": "A-SUB-001",
                "type": "subjective",
                "question": "Explain the difference between a list, tuple, set, and dictionary in Python. Give one practical situation where each would be useful in a data processing application.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains lists as ordered and mutable collections: 2 points",
                    "Explains tuples as ordered and immutable collections: 2 points",
                    "Explains sets as collections of unique values: 2 points",
                    "Explains dictionaries as key-value collections: 2 points",
                    "Provides relevant practical examples: 2 points"
                ],
                "expected_answer": "A list stores ordered mutable items, a tuple stores ordered immutable items, a set stores unique items, and a dictionary stores key-value pairs. For example, a list can store transaction records, a tuple can represent fixed coordinates, a set can identify unique customer IDs, and a dictionary can map customer IDs to account details."
            },
            {
                "id": "A-SUB-002",
                "type": "subjective",
                "question": "A Python data pipeline processes a large CSV file but crashes because the computer runs out of memory. Explain two ways you would redesign the pipeline to reduce memory usage.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains processing the CSV in chunks or batches: 3 points",
                    "Explains using generators or streaming instead of loading everything into memory: 3 points",
                    "Explains another relevant memory optimization, such as selecting required columns: 2 points",
                    "Explains why the suggested changes reduce memory consumption: 2 points"
                ],
                "expected_answer": "I would read the CSV in smaller chunks rather than loading the entire file into memory. I could also use generators to process records one at a time. Selecting only the required columns and releasing temporary objects would further reduce memory usage."
            },
            {
                "id": "A-SUB-003",
                "type": "subjective",
                "question": "What is the difference between ETL and ELT? Explain when an organization might choose each approach.",
                "max_points": 10,
                "marking_criteria": [
                    "Defines ETL as Extract, Transform, Load: 2 points",
                    "Defines ELT as Extract, Load, Transform: 2 points",
                    "Explains where transformation happens in each approach: 3 points",
                    "Provides suitable use cases for both: 3 points"
                ],
                "expected_answer": "ETL transforms data before loading it into the target system. ELT loads raw data first and transforms it inside the target system. ETL can suit systems requiring transformation before storage, while ELT is common in scalable cloud data warehouses."
            },
            {
                "id": "A-SUB-004",
                "type": "subjective",
                "question": "A pipeline processes the same transaction twice after a system restart. Explain what an idempotent operation means and describe how you would prevent duplicate transactions.",
                "max_points": 10,
                "marking_criteria": [
                    "Defines idempotency correctly: 3 points",
                    "Explains using unique transaction identifiers: 2 points",
                    "Explains deduplication or upsert operations: 3 points",
                    "Explains how retries can be handled safely: 2 points"
                ],
                "expected_answer": "An idempotent operation produces the same final result when repeated with the same input. I would assign each transaction a unique identifier, check whether it has already been processed, and use database constraints or upsert operations to prevent duplicate records."
            },
            {
                "id": "A-SUB-005",
                "type": "subjective",
                "question": "Explain the purpose of primary keys and foreign keys in relational databases. Use a customers table and an orders table to illustrate how they work together.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains the purpose of a primary key: 2 points",
                    "Explains the purpose of a foreign key: 2 points",
                    "Correctly identifies the customer ID in the customers table: 2 points",
                    "Correctly identifies the customer ID reference in the orders table: 2 points",
                    "Explains referential integrity: 2 points"
                ],
                "expected_answer": "A primary key uniquely identifies each customer in the customers table. The orders table can contain a customer_id foreign key that references the customers table. This connects orders to customers and helps enforce referential integrity."
            },
            {
                "id": "A-SUB-006",
                "type": "subjective",
                "question": "A Python application becomes slow when processing millions of records. Explain how you would investigate the performance problem and identify at least three ways to improve the application's efficiency.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains profiling or measuring performance to identify bottlenecks: 2 points",
                    "Explains choosing efficient data structures or algorithms: 2 points",
                    "Explains batching, streaming, or generator-based processing: 2 points",
                    "Explains reducing unnecessary database or network operations: 2 points",
                    "Explains testing and measuring improvements: 2 points"
                ],
                "expected_answer": "I would first profile the application to identify where time and memory are being used. I could improve algorithms and data structures, process records in batches or with generators, reduce repeated database queries, and measure performance again after each change."
            },
            {
                "id": "A-SUB-007",
                "type": "subjective",
                "question": "A SQL query joining three large tables takes several minutes to complete. Explain how you would investigate and improve its performance.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains examining the query execution plan: 2 points",
                    "Explains checking suitable indexes: 2 points",
                    "Explains reducing unnecessary columns and rows: 2 points",
                    "Explains reviewing join conditions and query structure: 2 points",
                    "Explains testing changes with realistic data: 2 points"
                ],
                "expected_answer": "I would inspect the execution plan to identify expensive scans and joins. I would check whether suitable indexes exist, select only required columns, filter rows early where appropriate, review join conditions, and compare query performance after each change."
            },
            {
                "id": "A-SUB-008",
                "type": "subjective",
                "question": "What is data quality in a data engineering project? Explain four data quality checks you would perform before loading records into a production database.",
                "max_points": 10,
                "marking_criteria": [
                    "Defines data quality clearly: 2 points",
                    "Explains completeness checks: 2 points",
                    "Explains validity and data type checks: 2 points",
                    "Explains uniqueness or duplicate checks: 2 points",
                    "Explains consistency or range checks: 2 points"
                ],
                "expected_answer": "Data quality describes how suitable and reliable data is for its intended use. I would check for missing required values, validate data types and formats, identify duplicate records, and check that values are consistent and within acceptable ranges."
            },
            {
                "id": "A-SUB-009",
                "type": "subjective",
                "question": "Explain the difference between batch processing and stream processing. Give one practical example of each and describe when each approach is appropriate.",
                "max_points": 10,
                "marking_criteria": [
                    "Defines batch processing: 2 points",
                    "Defines stream processing: 2 points",
                    "Provides a suitable batch processing example: 2 points",
                    "Provides a suitable stream processing example: 2 points",
                    "Explains when each approach is appropriate: 2 points"
                ],
                "expected_answer": "Batch processing handles accumulated data in groups, such as generating daily sales reports. Stream processing handles events continuously or near real time, such as detecting suspicious bank transactions. The choice depends on how quickly the data must be processed."
            },
            {
                "id": "A-SUB-010",
                "type": "subjective",
                "question": "A scheduled data pipeline fails halfway through its execution. Explain how you would design the pipeline so that it can recover safely without losing records or creating unnecessary duplicates.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains logging and monitoring failures: 2 points",
                    "Explains checkpoints or tracking processed records: 2 points",
                    "Explains safe retries and idempotent operations: 2 points",
                    "Explains transactions or staging before final loading: 2 points",
                    "Explains validation and recovery testing: 2 points"
                ],
                "expected_answer": "I would log failures and track processing progress with checkpoints. I would make writes idempotent, use transactions or staging where appropriate, retry failed steps safely, and validate the final data to prevent missing or duplicated records."
            },
            {
                "id": "A-SUB-011",
                "type": "subjective",
                "question": "Explain how you would design a data pipeline that extracts information from an API, validates the response, transforms the data, and loads it into a relational database.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains extracting data from the API: 2 points",
                    "Explains handling API errors and validating responses: 2 points",
                    "Explains transforming and cleaning the data: 2 points",
                    "Explains loading data into the database: 2 points",
                    "Explains logging, monitoring, or recovery: 2 points"
                ],
                "expected_answer": "I would request data from the API, check the response status and structure, validate required fields, transform the records into the required format, and load them into the database. I would also implement logging, error handling, retries, and monitoring."
            },
            {
                "id": "A-SUB-012",
                "type": "subjective",
                "question": "A dataset contains customer records with inconsistent date formats, missing values, and duplicate customer IDs. Explain how you would clean the dataset before using it for analysis.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains identifying and standardizing date formats: 2 points",
                    "Explains identifying and handling missing values: 2 points",
                    "Explains detecting duplicate customer IDs: 2 points",
                    "Explains applying appropriate validation rules: 2 points",
                    "Explains documenting and verifying cleaning results: 2 points"
                ],
                "expected_answer": "I would inspect the dataset, standardize dates into one consistent format, identify missing values and decide whether to fill or reject them, and detect duplicate customer IDs. I would apply validation rules and compare the cleaned dataset with the original to verify the changes."
            },
            {
                "id": "A-SUB-013",
                "type": "subjective",
                "question": "Explain the difference between multiprocessing, multithreading, and asynchronous programming in Python. Give an example of a workload where each approach may be useful.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains multiprocessing and separate processes: 2 points",
                    "Explains multithreading and shared process memory: 2 points",
                    "Explains asynchronous task scheduling: 2 points",
                    "Provides suitable examples for the approaches: 2 points",
                    "Explains the difference between CPU-bound and I/O-bound workloads: 2 points"
                ],
                "expected_answer": "Multiprocessing uses separate processes and can help with CPU-intensive work. Multithreading uses multiple threads within a process and can help with tasks waiting on I/O. Asynchronous programming allows tasks to make progress while awaiting operations, making it useful for many concurrent network requests."
            },
            {
                "id": "A-SUB-014",
                "type": "subjective",
                "question": "What is database normalization? Explain why normalization is useful and describe one situation where denormalization may be appropriate.",
                "max_points": 10,
                "marking_criteria": [
                    "Defines normalization: 2 points",
                    "Explains reducing unnecessary data duplication: 2 points",
                    "Explains how normalization supports data integrity: 2 points",
                    "Defines denormalization: 2 points",
                    "Provides a suitable denormalization use case: 2 points"
                ],
                "expected_answer": "Normalization organizes relational data to reduce unnecessary duplication and improve consistency. Denormalization deliberately combines or duplicates data to improve read performance, for example in an analytical reporting system where faster queries are important."
            },
            {
                "id": "A-SUB-015",
                "type": "subjective",
                "question": "You are responsible for a data pipeline that processes financial transactions. Explain five practices you would use to protect the data and make the pipeline reliable.",
                "max_points": 10,
                "marking_criteria": [
                    "Explains access control and authentication: 2 points",
                    "Explains encryption or secure credential handling: 2 points",
                    "Explains data validation and integrity checks: 2 points",
                    "Explains logging, monitoring, and alerting: 2 points",
                    "Explains backups, recovery, or safe retry mechanisms: 2 points"
                ],
                "expected_answer": "I would restrict access using authentication and role-based permissions, protect sensitive information with encryption, store credentials securely, validate transaction records, monitor pipeline failures, and maintain backups and safe recovery procedures."
            }
        ]
    }
}


def get_questions(level, question_type=None):
    """Return questions for a difficulty level."""

    if level not in PYTHON_QUESTION_BANK:
        return []

    if question_type:
        return PYTHON_QUESTION_BANK[level].get(
            question_type, []
        )

    questions = []

    for category in PYTHON_QUESTION_BANK[level].values():
        questions.extend(category)

    return questions


def get_general_assessment():
    """
    Build a general assessment from all three levels.

    Each level contributes:
    10 MCQs, 5 coding challenges and 5 subjective questions.

    Total: 60 questions.
    """

    general_questions = []

    for level in ["beginner", "intermediate", "advanced"]:

        general_questions.extend(
            PYTHON_QUESTION_BANK[level]["mcq"][:10]
        )

        general_questions.extend(
            PYTHON_QUESTION_BANK[level]["coding"][:5]
        )

        general_questions.extend(
            PYTHON_QUESTION_BANK[level]["subjective"][:5]
        )

    return general_questions


def get_question_counts():
    """Count available questions in each category."""

    counts = {}

    for level, categories in PYTHON_QUESTION_BANK.items():

        counts[level] = {
            category: len(questions)
            for category, questions in categories.items()
        }

    return counts


if __name__ == "__main__":

    print("SKILLBRIDGE AI - PYTHON QUESTION BANK")
    print("-------------------------------------")

    for level, categories in get_question_counts().items():

        print(f"\n{level.upper()}")

        for category, count in categories.items():
            print(f"{category.capitalize()}: {count}")

    print("\nBeginner MCQs:", len(
        get_questions("beginner", "mcq")
    ))

    print("General assessment questions:", len(
        get_general_assessment()
    ))
