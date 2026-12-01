
from flask import Flask, render_template, request, redirect, url_for, session, flash
from database import create_table, register_user, login_user
app = Flask(__name__)
app.secret_key = "pylearn-local-secret-key"

# Create the student database table
create_table()
modules = [
    
{
    "id": 1,
    "title": "Introduction to Python",
    "description": "Learn Python from the basics and understand how it works.",

    "overview": "Python is a high-level, general-purpose programming language. It is popular because its syntax is simple, readable and easy to understand. Python is used in web development, artificial intelligence, machine learning, automation and data science.",

    "topics": [
        "What is Python?",
        "History of Python",
        "Features of Python",
        "Applications of Python",
        "Installing Python",
        "Python Syntax",
        "First Python Program"
    ],

    "history": "Python was created by Guido van Rossum. Its development started in the late 1980s, and its first public release was in 1991. Python was designed to make programming easier and more readable.",

    "features": [
        "Easy to learn and understand",
        "Simple and readable syntax",
        "Free and open-source",
        "Platform independent",
        "Large collection of libraries",
        "Supports object-oriented programming"
    ],

    "applications": [
        "Web development",
        "Artificial Intelligence",
        "Machine Learning",
        "Data Science",
        "Automation",
        "Game development"
    ],

    "syntax": "print('Hello, World!')",

    "example": "print('Hello, World!')\n\nname = 'Student'\nprint('Welcome', name)",

    
"output": "Hello, World!\nWelcome Student",

"questions": [
    {
        "question": "Who created Python?",
        "options": [
            "James Gosling",
            "Guido van Rossum",
            "Dennis Ritchie",
            "Bjarne Stroustrup"
        ],
        "answer": "Guido van Rossum"
    },
    {
        "question": "In which year was Python first publicly released?",
        "options": [
            "1985",
            "1991",
            "2000",
            "2010"
        ],
        "answer": "1991"
    },
    {
        "question": "Which function is used to display output in Python?",
        "options": [
            "input()",
            "display()",
            "print()",
            "show()"
        ],
        "answer": "print()"
    },
    {
        "question": "Which type of language is Python?",
        "options": [
            "High-level language",
            "Machine language",
            "Assembly language",
            "Binary language"
        ],
        "answer": "High-level language"
    },
    {
        "question": "Which of these is an application of Python?",
        "options": [
            "Artificial Intelligence",
            "Machine Learning",
            "Web Development",
            "All of the above"
        ],
        "answer": "All of the above"
    }
]

},

    
{
    "id": 2,
    "title": "Variables and Data Types",
    "description": "Understand Python variables and different data types.",

    "overview": "Variables are used to store information in a Python program. A variable is a name that refers to a value. Python automatically identifies the data type based on the value assigned to the variable.",

    "topics": [
        "What are Variables?",
        "Rules for Naming Variables",
        "Integer Data Type",
        "Float Data Type",
        "String Data Type",
        "Boolean Data Type",
        "Type Conversion"
    ],

    "extra_sections": [
        {
            "heading": "1. What are Variables?",
            "text": "A variable is a name used to store a value in a program. Variables help us save and reuse information whenever required.",
            "code": "name = 'Anu'\nage = 19\n\nprint(name)\nprint(age)",
            "output": "Anu\n19"
        },
        {
            "heading": "2. Rules for Naming Variables",
            "text": "Python variable names should follow certain rules:",
            "items": [
                "A variable name must start with a letter or underscore.",
                "A variable name cannot start with a number.",
                "Variable names can contain letters, numbers and underscores.",
                "Spaces are not allowed in variable names.",
                "Python keywords cannot be used as variable names.",
                "Variable names are case-sensitive."
            ],
            "code": "student_name = 'Anu'\nage2 = 19\n_total = 500\n\nprint(student_name)\nprint(age2)\nprint(_total)",
            "output": "Anu\n19\n500"
        },
        {
            "heading": "3. Python Data Types",
            "text": "A data type identifies the kind of value stored in a variable. Python supports several built-in data types.",
            "items": [
                "Integer (int): Stores whole numbers, such as 10 and 25.",
                "Float (float): Stores decimal numbers, such as 5.5 and 10.75.",
                "String (str): Stores text, such as 'Hello' and 'Python'.",
                "Boolean (bool): Stores either True or False."
            ],
            "code": "age = 19\nheight = 5.5\nname = 'Anu'\nis_student = True\n\nprint(type(age))\nprint(type(height))\nprint(type(name))\nprint(type(is_student))",
            "output": "<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>"
        },
        {
            "heading": "4. Type Conversion",
            "text": "Type conversion means changing a value from one data type to another. Python provides functions such as int(), float() and str() for this purpose.",
            "code": "number = '25'\nconverted_number = int(number)\n\nprint(converted_number + 5)",
            "output": "30"
        }
    ],

    "example": "name = 'Anu'\nage = 19\nheight = 5.5\nis_student = True\n\nprint(name)\nprint(age)\nprint(height)\nprint(is_student)\nprint(type(name))",

    "output": "Anu\n19\n5.5\nTrue\n<class 'str'>",

    "questions": [
        {
            "question": "Which symbol is used for assigning a value to a variable?",
            "options": ["+", "=", "==", "*"],
            "answer": "="
        },
        {
            "question": "Which data type is used to store whole numbers?",
            "options": ["float", "str", "int", "bool"],
            "answer": "int"
        },
        {
            "question": "Which data type is used to store text?",
            "options": ["int", "str", "bool", "float"],
            "answer": "str"
        },
        {
            "question": "Which is a valid Python variable name?",
            "options": ["2name", "student name", "student_name", "class"],
            "answer": "student_name"
        },
        {
            "question": "What is the result of int('25') + 5?",
            "options": ["255", "30", "25.5", "Error"],
            "answer": "30"
        }
    ]
},

    
{
    "id": 3,
    "title": "Operators",
    "description": "Learn how Python operators perform calculations and comparisons.",

    "overview": "Operators are special symbols or keywords used to perform operations on variables and values. Python provides different types of operators for mathematical calculations, comparisons, logical decisions and other operations.",

    "topics": [
        "What are Operators?",
        "Arithmetic Operators",
        "Comparison Operators",
        "Logical Operators",
        "Assignment Operators",
        "Membership Operators",
        "Identity Operators",
        "Bitwise Operators"
    ],

    "extra_sections": [
        {
            "heading": "1. What are Operators?",
            "text": "Operators are symbols or keywords that perform operations on values and variables. For example, the plus (+) operator adds two numbers.",
            "code": "a = 10\nb = 5\n\nresult = a + b\nprint(result)",
            "output": "15"
        },
        {
            "heading": "2. Arithmetic Operators",
            "text": "Arithmetic operators are used to perform mathematical calculations such as addition, subtraction, multiplication and division.",
            "items": [
                "+ Addition: Adds two values.",
                "- Subtraction: Subtracts one value from another.",
                "* Multiplication: Multiplies two values.",
                "/ Division: Divides one value by another.",
                "// Floor Division: Returns the quotient rounded down.",
                "% Modulus: Returns the remainder.",
                "** Exponentiation: Calculates the power."
            ],
            "code": "a = 10\nb = 3\n\nprint(a + b)\nprint(a - b)\nprint(a * b)\nprint(a / b)\nprint(a // b)\nprint(a % b)\nprint(a ** b)",
            "output": "13\n7\n30\n3.3333333333333335\n3\n1\n1000"
        },
        {
            "heading": "3. Comparison Operators",
            "text": "Comparison operators compare two values and return either True or False.",
            "items": [
                "== Equal to",
                "!= Not equal to",
                "> Greater than",
                "< Less than",
                ">= Greater than or equal to",
                "<= Less than or equal to"
            ],
            "code": "a = 10\nb = 5\n\nprint(a > b)\nprint(a < b)\nprint(a == b)\nprint(a != b)",
            "output": "True\nFalse\nFalse\nTrue"
        },
        {
            "heading": "4. Logical Operators",
            "text": "Logical operators are used to combine or reverse conditions. Python provides and, or and not.",
            "items": [
                "and: True when both conditions are True.",
                "or: True when at least one condition is True.",
                "not: Reverses a Boolean value."
            ],
            "code": "x = True\ny = False\n\nprint(x and y)\nprint(x or y)\nprint(not x)",
            "output": "False\nTrue\nFalse"
        },
        {
            "heading": "5. Assignment Operators",
            "text": "Assignment operators are used to assign values to variables or update their existing values.",
            "items": [
                "= Assign a value.",
                "+= Add and assign.",
                "-= Subtract and assign.",
                "*= Multiply and assign.",
                "/= Divide and assign."
            ],
            "code": "number = 10\nnumber += 5\nprint(number)\n\nnumber -= 3\nprint(number)",
            "output": "15\n12"
        },
        {
            "heading": "6. Membership Operators",
            "text": "Membership operators check whether a value exists inside a sequence such as a string, list or tuple.",
            "code": "fruits = ['apple', 'mango', 'banana']\n\nprint('mango' in fruits)\nprint('orange' not in fruits)",
            "output": "True\nTrue"
        },
        {
            "heading": "7. Identity Operators",
            "text": "Identity operators check whether two variables refer to the same object in memory. Python uses is and is not.",
            "code": "a = [1, 2, 3]\nb = a\nc = [1, 2, 3]\n\nprint(a is b)\nprint(a is c)\nprint(a is not c)",
            "output": "True\nFalse\nTrue"
        },
        {
            "heading": "8. Bitwise Operators",
            "text": "Bitwise operators perform operations on the binary representations of integers. They include &, |, ^, ~, << and >>.",
            "code": "a = 5\nb = 3\n\nprint(a & b)\nprint(a | b)\nprint(a ^ b)",
            "output": "1\n7\n6"
        }
    ],

    "example": "a = 10\nb = 5\n\nprint('Addition:', a + b)\nprint('Subtraction:', a - b)\nprint('Multiplication:', a * b)\nprint('Division:', a / b)\nprint('Comparison:', a > b)",

    "output": "Addition: 15\nSubtraction: 5\nMultiplication: 50\nDivision: 2.0\nComparison: True",

    "questions": [
        {
            "question": "Which operator is used for exponentiation in Python?",
            "options": ["*", "**", "//", "%"],
            "answer": "**"
        },
        {
            "question": "What is the result of 10 // 3 in Python?",
            "options": ["3.33", "3", "1", "10"],
            "answer": "3"
        },
        {
            "question": "Which operator checks whether two values are equal?",
            "options": ["=", "==", "!=", ">"],
            "answer": "=="
        },
        {
            "question": "When does the 'and' operator return True?",
            "options": [
                "When both conditions are True",
                "When both conditions are False",
                "When only one condition is True",
                "When neither condition is checked"
            ],
            "answer": "When both conditions are True"
        },
        {
            "question": "What does the += operator do?",
            "options": [
                "Subtracts and assigns",
                "Adds and assigns",
                "Compares two values",
                "Divides and assigns"
            ],
            "answer": "Adds and assigns"
        }
    ]
},

    
{
    "id": 4,
    "title": "Conditional Statements",
    "description": "Learn how Python makes decisions using conditions.",

    "overview": "Conditional statements allow a Python program to make decisions. They execute different blocks of code depending on whether a condition is True or False.",

    "topics": [
        "Introduction to Conditional Statements",
        "if Statement",
        "if-else Statement",
        "if-elif-else Statement",
        "Nested if Statements",
        "Logical Conditions"
    ],

    "extra_sections": [
        {
            "heading": "1. What are Conditional Statements?",
            "text": "Conditional statements help programs make decisions. They check conditions and execute code based on the result.",
            "code": "age = 18\n\nif age >= 18:\n    print('Eligible to vote')",
            "output": "Eligible to vote"
        },
        {
            "heading": "2. if Statement",
            "text": "The if statement executes a block of code only when the given condition is True. A colon is required after the condition, and the block must be indented.",
            "code": "marks = 80\n\nif marks >= 35:\n    print('Pass')",
            "output": "Pass"
        },
        {
            "heading": "3. if-else Statement",
            "text": "The if-else statement provides two possible paths. The if block runs when the condition is True; otherwise, the else block runs.",
            "code": "number = 7\n\nif number % 2 == 0:\n    print('Even number')\nelse:\n    print('Odd number')",
            "output": "Odd number"
        },
        {
            "heading": "4. if-elif-else Statement",
            "text": "The elif keyword means else if. It is used to check multiple conditions one after another.",
            "code": "marks = 85\n\nif marks >= 90:\n    print('Grade A+')\nelif marks >= 75:\n    print('Grade A')\nelif marks >= 50:\n    print('Grade B')\nelse:\n    print('Needs Improvement')",
            "output": "Grade A"
        },
        {
            "heading": "5. Nested if Statements",
            "text": "A nested if statement is an if statement placed inside another if statement. It is useful when one condition should be checked only after another condition is satisfied.",
            "code": "age = 20\nhas_id = True\n\nif age >= 18:\n    if has_id:\n        print('Entry allowed')\n    else:\n        print('ID required')\nelse:\n    print('Not eligible')",
            "output": "Entry allowed"
        },
        {
            "heading": "6. Logical Conditions",
            "text": "Logical operators such as and, or and not can combine conditions inside if statements.",
            "code": "age = 20\n\nif age >= 18 and age <= 60:\n    print('Eligible')\nelse:\n    print('Not eligible')",
            "output": "Eligible"
        }
    ],

    "example": "temperature = 32\n\nif temperature > 35:\n    print('Very Hot')\nelif temperature >= 25:\n    print('Warm Weather')\nelse:\n    print('Cool Weather')",

    "output": "Warm Weather",

    "questions": [
        {
            "question": "Which keyword is used to check a condition in Python?",
            "options": ["for", "if", "def", "print"],
            "answer": "if"
        },
        {
            "question": "Which keyword executes when the if condition is False?",
            "options": ["elif", "while", "else", "break"],
            "answer": "else"
        },
        {
            "question": "What is the output when number = 8 and we check number % 2 == 0?",
            "options": ["True", "False", "8", "0"],
            "answer": "True"
        },
        {
            "question": "Which keyword checks another condition after an if?",
            "options": ["else", "elif", "for", "continue"],
            "answer": "elif"
        },
        {
            "question": "What is a nested if statement?",
            "options": [
                "An if statement inside another if statement",
                "An if statement without a condition",
                "An if statement inside a comment",
                "A loop inside a function"
            ],
            "answer": "An if statement inside another if statement"
        }
    ]
},

    
{
    "id": 5,
    "title": "Loops",
    "description": "Learn how to repeat statements using Python loops.",

    "overview": "Loops are used to execute a block of code repeatedly. Python provides for loops and while loops to perform repetitive tasks efficiently.",

    "topics": [
        "Introduction to Loops",
        "for Loop",
        "while Loop",
        "range() Function",
        "break Statement",
        "continue Statement",
        "Nested Loops"
    ],

    "extra_sections": [
        {
            "heading": "1. Introduction to Loops",
            "text": "A loop repeats a block of code while a condition is satisfied or for each item in a sequence. Loops reduce repeated code.",
            "code": "for i in range(1, 4):\n    print('Hello Python')",
            "output": "Hello Python\nHello Python\nHello Python"
        },
        {
            "heading": "2. for Loop",
            "text": "A for loop is used to iterate over a sequence such as a list, string or range of numbers.",
            "code": "for number in range(1, 6):\n    print(number)",
            "output": "1\n2\n3\n4\n5"
        },
        {
            "heading": "3. while Loop",
            "text": "A while loop repeats its code as long as the given condition remains True. Make sure the condition eventually becomes False to avoid an infinite loop.",
            "code": "count = 1\n\nwhile count <= 5:\n    print(count)\n    count += 1",
            "output": "1\n2\n3\n4\n5"
        },
        {
            "heading": "4. range() Function",
            "text": "The range() function generates a sequence of numbers. It is commonly used with for loops. The ending value is not included.",
            "code": "for number in range(2, 11, 2):\n    print(number)",
            "output": "2\n4\n6\n8\n10"
        },
        {
            "heading": "5. break Statement",
            "text": "The break statement immediately stops the nearest enclosing loop.",
            "code": "for number in range(1, 6):\n    if number == 4:\n        break\n    print(number)",
            "output": "1\n2\n3"
        },
        {
            "heading": "6. continue Statement",
            "text": "The continue statement skips the remaining statements in the current iteration and moves to the next iteration.",
            "code": "for number in range(1, 6):\n    if number == 3:\n        continue\n    print(number)",
            "output": "1\n2\n4\n5"
        },
        {
            "heading": "7. Nested Loops",
            "text": "A nested loop is a loop inside another loop. The inner loop runs for each iteration of the outer loop.",
            "code": "for i in range(1, 3):\n    for j in range(1, 3):\n        print(i, j)",
            "output": "1 1\n1 2\n2 1\n2 2"
        }
    ],

    "example": "total = 0\n\nfor number in range(1, 6):\n    total += number\n\nprint('Sum:', total)",

    "output": "Sum: 15",

    "questions": [
        {
            "question": "Which loop is commonly used to iterate over a sequence?",
            "options": ["if", "for", "def", "class"],
            "answer": "for"
        },
        {
            "question": "Which function is commonly used to generate a number sequence?",
            "options": ["print()", "input()", "range()", "type()"],
            "answer": "range()"
        },
        {
            "question": "Which statement immediately stops a loop?",
            "options": ["continue", "pass", "break", "return"],
            "answer": "break"
        },
        {
            "question": "What does continue do in a loop?",
            "options": [
                "Stops the entire program",
                "Skips the current iteration",
                "Restarts the computer",
                "Ends the function"
            ],
            "answer": "Skips the current iteration"
        },
        {
            "question": "What is the output of range(1, 4) when printed using a for loop?",
            "options": [
                "1 2 3",
                "1 2 3 4",
                "0 1 2 3",
                "2 3 4"
            ],
            "answer": "1 2 3"
        }
    ]
},

    
{
    "id": 6,
    "title": "Functions",
    "description": "Learn how to create and use reusable Python functions.",

    "overview": "A function is a reusable block of code designed to perform a particular task. Functions make programs organized, readable and easier to maintain.",

    "topics": [
        "Introduction to Functions",
        "Defining a Function",
        "Calling a Function",
        "Parameters and Arguments",
        "Return Statement",
        "Default Arguments",
        "Keyword Arguments",
        "Recursive Functions"
    ],

    "extra_sections": [
        {
            "heading": "1. Introduction to Functions",
            "text": "Functions help divide a large program into smaller reusable blocks. Python provides built-in functions such as print(), input() and len().",
            "code": "print('Welcome to Python')\nprint(len('Python'))",
            "output": "Welcome to Python\n6"
        },
        {
            "heading": "2. Defining a Function",
            "text": "The def keyword is used to define a function. A function contains a name and a block of indented code.",
            "code": "def greet():\n    print('Hello Student')",
            "output": "No output until the function is called."
        },
        {
            "heading": "3. Calling a Function",
            "text": "A function runs when it is called using its name followed by parentheses.",
            "code": "def greet():\n    print('Hello Student')\n\ngreet()",
            "output": "Hello Student"
        },
        {
            "heading": "4. Parameters and Arguments",
            "text": "A parameter is a variable written in a function definition. An argument is the actual value passed when calling that function.",
            "code": "def greet(name):\n    print('Hello', name)\n\ngreet('Anu')",
            "output": "Hello Anu"
        },
        {
            "heading": "5. Return Statement",
            "text": "The return statement sends a result back from a function. The returned value can be stored or used in another expression.",
            "code": "def add(a, b):\n    return a + b\n\nresult = add(10, 5)\nprint(result)",
            "output": "15"
        },
        {
            "heading": "6. Default Arguments",
            "text": "A default argument has a predefined value. Python uses this value when the caller does not provide an argument for that parameter.",
            "code": "def greet(name='Student'):\n    print('Welcome', name)\n\ngreet()\ngreet('Anu')",
            "output": "Welcome Student\nWelcome Anu"
        },
        {
            "heading": "7. Keyword Arguments",
            "text": "Keyword arguments pass values by specifying the parameter names. This makes function calls easier to understand.",
            "code": "def student(name, age):\n    print(name, age)\n\nstudent(age=19, name='Anu')",
            "output": "Anu 19"
        },
        {
            "heading": "8. Recursive Functions",
            "text": "A recursive function is a function that calls itself. It should have a base condition to stop further recursive calls.",
            "code": "def factorial(n):\n    if n == 0:\n        return 1\n    return n * factorial(n - 1)\n\nprint(factorial(5))",
            "output": "120"
        }
    ],

    "example": "def calculate_area(length, width):\n    return length * width\n\narea = calculate_area(10, 5)\nprint('Area:', area)",

    "output": "Area: 50",

    "questions": [
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["function", "def", "fun", "return"],
            "answer": "def"
        },
        {
            "question": "Which statement sends a value back from a function?",
            "options": ["print", "input", "return", "break"],
            "answer": "return"
        },
        {
            "question": "What is an argument in a function call?",
            "options": [
                "The actual value passed to a function",
                "The function name",
                "The return keyword",
                "A comment inside a function"
            ],
            "answer": "The actual value passed to a function"
        },
        {
            "question": "What is a recursive function?",
            "options": [
                "A function that calls itself",
                "A function without a name",
                "A function that only prints text",
                "A function that cannot return values"
            ],
            "answer": "A function that calls itself"
        },
        {
            "question": "What is the output of a function that returns 10 + 5?",
            "options": ["5", "10", "15", "105"],
            "answer": "15"
        }
    ]
},

    
{
    "id": 7,
    "title": "Lists, Tuples and Dictionaries",
    "description": "Learn how to store and manage collections of data in Python.",

    "overview": "Python provides different data structures to store multiple values in a single variable. Lists, tuples and dictionaries are commonly used collections. They help organize, access and manage data efficiently.",

    "topics": [
        "Introduction to Data Structures",
        "Lists",
        "List Indexing",
        "List Methods",
        "Tuples",
        "Tuple Operations",
        "Dictionaries",
        "Dictionary Methods"
    ],

    "extra_sections": [
        {
            "heading": "1. Introduction to Data Structures",
            "text": "Data structures are used to store and organize multiple values. Python provides lists, tuples, sets and dictionaries.",
            "code": "numbers = [10, 20, 30]\nprint(numbers)",
            "output": "[10, 20, 30]"
        },
        {
            "heading": "2. Lists",
            "text": "A list is an ordered and mutable collection. Mutable means its elements can be changed after the list is created. Lists are written using square brackets.",
            "code": "fruits = ['Apple', 'Mango', 'Banana']\n\nprint(fruits)\nprint(fruits[0])",
            "output": "['Apple', 'Mango', 'Banana']\nApple"
        },
        {
            "heading": "3. List Indexing",
            "text": "Indexing is used to access individual list elements. Python list indexing starts at 0. Negative indexing accesses elements from the end.",
            "code": "colors = ['Red', 'Blue', 'Green']\n\nprint(colors[0])\nprint(colors[2])\nprint(colors[-1])",
            "output": "Red\nGreen\nGreen"
        },
        {
            "heading": "4. List Methods",
            "text": "List methods are built-in operations used to modify or inspect lists.",
            "items": [
                "append(): Adds an element at the end.",
                "insert(): Adds an element at a specified position.",
                "remove(): Removes a matching element.",
                "pop(): Removes and returns an element.",
                "sort(): Sorts the list.",
                "reverse(): Reverses the list."
            ],
            "code": "numbers = [10, 20, 30]\nnumbers.append(40)\nnumbers.remove(20)\n\nprint(numbers)",
            "output": "[10, 30, 40]"
        },
        {
            "heading": "5. Tuples",
            "text": "A tuple is an ordered and immutable collection. Immutable means its elements cannot be changed after creation. Tuples are written using parentheses.",
            "code": "colors = ('Red', 'Blue', 'Green')\n\nprint(colors)\nprint(colors[1])",
            "output": "('Red', 'Blue', 'Green')\nBlue"
        },
        {
            "heading": "6. Tuple Operations",
            "text": "Tuple operations include indexing, slicing, concatenation and repetition. Tuples also support methods such as count() and index().",
            "code": "numbers = (10, 20, 30, 20)\n\nprint(numbers.count(20))\nprint(numbers.index(30))",
            "output": "2\n2"
        },
        {
            "heading": "7. Dictionaries",
            "text": "A dictionary stores data as key-value pairs. Dictionaries are mutable and are written using curly braces. Keys are used to access their corresponding values.",
            "code": "student = {\n    'name': 'Anu',\n    'age': 19,\n    'course': 'Python'\n}\n\nprint(student['name'])\nprint(student['age'])",
            "output": "Anu\n19"
        },
        {
            "heading": "8. Dictionary Methods",
            "text": "Dictionary methods help access, add, update and remove key-value pairs.",
            "items": [
                "keys(): Returns all keys.",
                "values(): Returns all values.",
                "items(): Returns key-value pairs.",
                "get(): Gets the value of a key.",
                "update(): Adds or updates entries.",
                "pop(): Removes a specified key."
            ],
            "code": "student = {'name': 'Anu', 'age': 19}\n\nprint(student.get('name'))\nstudent['age'] = 20\nprint(student['age'])",
            "output": "Anu\n20"
        }
    ],

    "example": "fruits = ['Apple', 'Mango']\ncolors = ('Red', 'Blue')\nstudent = {'name': 'Anu', 'age': 19}\n\nprint(fruits)\nprint(colors)\nprint(student)",

    "output": "['Apple', 'Mango']\n('Red', 'Blue')\n{'name': 'Anu', 'age': 19}",

    "questions": [
        {
            "question": "Which brackets are used to create a Python list?",
            "options": ["()", "[]", "{}", "<>"],
            "answer": "[]"
        },
        {
            "question": "Which data structure is immutable?",
            "options": ["List", "Dictionary", "Tuple", "Set"],
            "answer": "Tuple"
        },
        {
            "question": "Which method adds an element to the end of a list?",
            "options": ["remove()", "append()", "sort()", "clear()"],
            "answer": "append()"
        },
        {
            "question": "How is dictionary data stored?",
            "options": [
                "Key-value pairs",
                "Only individual numbers",
                "Only ordered positions",
                "Binary values only"
            ],
            "answer": "Key-value pairs"
        },
        {
            "question": "Which method is used to access a dictionary value safely with a key?",
            "options": ["append()", "sort()", "get()", "reverse()"],
            "answer": "get()"
        }
    ]
},

]


@app.route("/")
def home():
    return render_template("index.html", modules=modules)


@app.route("/module/<int:module_id>")
def module_detail(module_id):
    selected_module = next(
        (m for m in modules if m["id"] == module_id),
        None
    )

    if selected_module is None:
        return "Module not found", 404

    return render_template("module.html", module=selected_module)


@app.route("/module/<int:module_id>/practice", methods=["GET", "POST"])

@app.route("/module/<int:module_id>/practice", methods=["GET", "POST"])
def module_practice(module_id):

    selected_module = next(
        (m for m in modules if m["id"] == module_id),
        None
    )

    if selected_module is None:
        return "Module not found", 404

    questions = selected_module.get("questions", [])
    score = None
    results = []

    if request.method == "POST":
        score = 0

        for i, question in enumerate(questions):

            selected_answer = request.form.get(f"question_{i}")
            correct_answer = question["answer"]

            is_correct = selected_answer == correct_answer

            if is_correct:
                score += 1

            results.append({
                "selected_answer": selected_answer,
                "correct_answer": correct_answer,
                "is_correct": is_correct
            })

    
    return render_template(
        "practice.html",
        module=selected_module,
        questions=questions,
        score=score,
        results=results
    )


# Student Registration
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("Please fill in all fields.")

        elif len(password) < 6:
            flash("Password must contain at least 6 characters.")

        elif register_user(name, email, password):
            flash("Registration successful! Please login.")
            return redirect(url_for("login"))

        else:
            flash("This email is already registered.")

    return render_template("register.html")


# Student Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        student = login_user(email, password)

        if student:
            session["student_id"] = student["id"]
            session["student_name"] = student["name"]

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")


# Student Dashboard
@app.route("/dashboard")
def dashboard():

    if "student_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        student_name=session["student_name"]
    )


# Student Logout
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True, port=5001)

