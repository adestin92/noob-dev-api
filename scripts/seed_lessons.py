import sys
import os

# Ensure project root is on sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from sqlmodel import Session, SQLModel, select
from app.database import engine
from app.models import Lesson


def seed():
    print("Creating tables (if needed) and seeding lessons...")
    print("Using DB:", engine.url)
    SQLModel.metadata.create_all(engine)
    
    with Session(engine) as session:
        existing = session.exec(select(Lesson)).all()
        if existing and len(existing) > 0:
            print("Lessons already seeded — skipping.")
            return

        lessons = [
            # ==================== VARIABLES LESSONS ====================
            Lesson(
                title="Introduction to Variables",
                topic="variables",
                difficulty="easy",
                order=1,
                description="Learn what variables are and how to create them in Python",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Variables are containers for storing data values. In Python, you don't need to declare a variable's type - Python figures it out automatically!"
                        },
                        {
                            "type": "code",
                            "content": "Creating your first variables",
                            "code_example": {
                                "language": "python",
                                "code": "# Create a variable\nname = \"Alice\"\nage = 25\nheight = 5.6\n\nprint(name)   # Alice\nprint(age)    # 25\nprint(height) # 5.6",
                                "explanation": "Variables are created by assigning a value using the = operator. Python automatically determines the data type."
                            }
                        },
                        {
                            "type": "tip",
                            "content": "Variable names should be descriptive. Use lowercase with underscores for multi-word names (snake_case)."
                        },
                        {
                            "type": "code",
                            "content": "Variable Assignment Rules",
                            "code_example": {
                                "language": "python",
                                "code": "# Good variable names\nuser_name = \"Bob\"\ntotal_count = 100\nis_valid = True\n\n# Bad variable names (avoid these)\n# 2nd_name = \"Bad\"  # Can't start with number\n# user-name = \"Bad\" # No hyphens allowed\n# for = \"Bad\"       # Can't use keywords",
                                "explanation": "Variable names must start with a letter or underscore, can contain numbers after the first character, and cannot be Python keywords."
                            }
                        }
                    ]
                },
                related_problems=[1, 2]
            ),
            
            Lesson(
                title="Variable Assignment and Reassignment",
                topic="variables",
                difficulty="easy",
                order=2,
                description="Understand how variables store values and can be changed",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Variables in Python can be reassigned to new values at any time. When you assign one variable to another, Python copies the value."
                        },
                        {
                            "type": "code",
                            "content": "Variable Assignment",
                            "code_example": {
                                "language": "python",
                                "code": "x = 5\nprint(x)  # 5\n\n# Reassign x to a new value\nx = 10\nprint(x)  # 10\n\n# Assign y to x's current value\ny = x\nprint(y)  # 10\n\n# Changing x doesn't affect y\nx = 20\nprint(x)  # 20\nprint(y)  # 10 (still the old value)",
                                "explanation": "When you assign y = x, Python copies x's value to y. They become independent variables."
                            }
                        },
                        {
                            "type": "warning",
                            "content": "Variables store values, not references to other variables. Changing one doesn't affect the other (for simple types like numbers and strings)."
                        }
                    ]
                },
                related_problems=[1]
            ),
            
            Lesson(
                title="Multiple Assignment and Swapping",
                topic="variables",
                difficulty="medium",
                order=3,
                description="Learn Python's tuple unpacking for assigning multiple variables at once",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Python allows you to assign multiple variables in one line using tuple unpacking. This is incredibly useful for swapping values!"
                        },
                        {
                            "type": "code",
                            "content": "Multiple Assignment",
                            "code_example": {
                                "language": "python",
                                "code": "# Assign multiple variables at once\na, b, c = 1, 2, 3\nprint(a)  # 1\nprint(b)  # 2\nprint(c)  # 3\n\n# Unpack a list or tuple\ncoordinates = (10, 20)\nx, y = coordinates\nprint(x)  # 10\nprint(y)  # 20",
                                "explanation": "Tuple unpacking allows you to assign multiple variables simultaneously. The number of variables must match the number of values."
                            }
                        },
                        {
                            "type": "code",
                            "content": "Swapping Variables the Python Way",
                            "code_example": {
                                "language": "python",
                                "code": "# Traditional swap (most languages)\nx = 5\ny = 10\ntemp = x  # Need temporary variable\nx = y\ny = temp\nprint(x, y)  # 10 5\n\n# Python's elegant swap\na = 5\nb = 10\na, b = b, a  # Swap in one line!\nprint(a, b)  # 10 5",
                                "explanation": "Python's tuple unpacking makes swapping variables incredibly simple - no temporary variable needed!"
                            }
                        },
                        {
                            "type": "tip",
                            "content": "The swap works because Python evaluates the right side (b, a) completely before assigning to the left side."
                        }
                    ]
                },
                related_problems=[3, 4]
            ),
            
            Lesson(
                title="Variable Scope",
                topic="variables",
                difficulty="medium",
                order=4,
                description="Understand local vs global variables and scope rules",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Variable scope determines where a variable can be accessed. Python has two main scopes: global (accessible anywhere) and local (only inside functions)."
                        },
                        {
                            "type": "code",
                            "content": "Global vs Local Scope",
                            "code_example": {
                                "language": "python",
                                "code": "# Global variable\nx = 100\n\ndef my_function():\n    # Local variable (shadows global x)\n    x = 5\n    print(\"Inside function:\", x)  # 5\n\nmy_function()\nprint(\"Outside function:\", x)  # 100\n\n# Global x is unchanged",
                                "explanation": "Variables defined inside functions are local. They don't affect global variables with the same name."
                            }
                        },
                        {
                            "type": "code",
                            "content": "Using Global Variables",
                            "code_example": {
                                "language": "python",
                                "code": "counter = 0\n\ndef increment():\n    global counter  # Declare we're using global\n    counter += 1\n    print(counter)\n\nincrement()  # 1\nincrement()  # 2\nprint(counter)  # 2",
                                "explanation": "Use the 'global' keyword to modify a global variable inside a function. Without it, Python creates a local variable instead."
                            }
                        },
                        {
                            "type": "warning",
                            "content": "Avoid using global variables when possible. They can make code harder to understand and debug. Pass values as function parameters instead."
                        }
                    ]
                },
                related_problems=[5]
            ),
            
            # ==================== TYPES LESSONS ====================
            Lesson(
                title="Python Data Types Overview",
                topic="types",
                difficulty="easy",
                order=1,
                description="Learn about Python's built-in data types and how to check them",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Python has several built-in data types: integers (int), floating-point numbers (float), strings (str), booleans (bool), and more. Python automatically determines the type based on the value."
                        },
                        {
                            "type": "code",
                            "content": "Common Data Types",
                            "code_example": {
                                "language": "python",
                                "code": "# Integer\nage = 25\nprint(type(age))  # <class 'int'>\n\n# Float (decimal number)\nheight = 5.9\nprint(type(height))  # <class 'float'>\n\n# String\nname = \"Alice\"\nprint(type(name))  # <class 'str'>\n\n# Boolean\nis_student = True\nprint(type(is_student))  # <class 'bool'>",
                                "explanation": "Use the type() function to check what type a variable is. Python automatically assigns the appropriate type."
                            }
                        },
                        {
                            "type": "tip",
                            "content": "Python is dynamically typed - variables can change type during program execution. A variable that starts as an int can become a string later."
                        }
                    ]
                },
                related_problems=[6]
            ),
            
            Lesson(
                title="Type Conversion",
                topic="types",
                difficulty="easy",
                order=2,
                description="Convert between different data types in Python",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Type conversion (also called type casting) allows you to convert values from one type to another. This is useful when reading user input or performing calculations."
                        },
                        {
                            "type": "code",
                            "content": "Converting Between Types",
                            "code_example": {
                                "language": "python",
                                "code": "# String to integer\nage_str = \"25\"\nage = int(age_str)\nprint(age + 5)  # 30\n\n# Integer to string\ncount = 100\nmessage = \"Count: \" + str(count)\nprint(message)  # Count: 100\n\n# String to float\nprice = float(\"19.99\")\nprint(price * 2)  # 39.98\n\n# Integer to float\nwhole_number = 10\ndecimal = float(whole_number)\nprint(decimal)  # 10.0",
                                "explanation": "Use int(), str(), float(), and bool() functions to convert between types."
                            }
                        },
                        {
                            "type": "warning",
                            "content": "Not all conversions are possible! Trying to convert a non-numeric string to int will cause an error: int('hello') will fail."
                        }
                    ]
                },
                related_problems=[7]
            ),
            
            Lesson(
                title="Mutable vs Immutable Types",
                topic="types",
                difficulty="medium",
                order=3,
                description="Understand which types can be changed and which cannot",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "In Python, some types are mutable (can be changed) and others are immutable (cannot be changed). This affects how you work with variables and can prevent bugs."
                        },
                        {
                            "type": "code",
                            "content": "Immutable Types",
                            "code_example": {
                                "language": "python",
                                "code": "# Strings are immutable\ntext = \"hello\"\ntext[0] = \"H\"  # ERROR! Can't modify\n\n# Instead, create a new string\ntext = \"Hello\"  # This works\n\n# Numbers are immutable\nx = 5\nx = x + 1  # Creates new value, doesn't modify 5\n\n# Tuples are immutable\npoint = (3, 4)\npoint[0] = 5  # ERROR! Can't modify",
                                "explanation": "Immutable types: int, float, str, tuple, bool. You can't change them in place - you must create new values."
                            }
                        },
                        {
                            "type": "code",
                            "content": "Mutable Types",
                            "code_example": {
                                "language": "python",
                                "code": "# Lists are mutable\nnumbers = [1, 2, 3]\nnumbers[0] = 10  # Works!\nprint(numbers)  # [10, 2, 3]\n\nnumbers.append(4)  # Can modify in place\nprint(numbers)  # [10, 2, 3, 4]\n\n# Dictionaries are mutable\nperson = {\"name\": \"Alice\", \"age\": 25}\nperson[\"age\"] = 26  # Works!\nprint(person)  # {'name': 'Alice', 'age': 26}",
                                "explanation": "Mutable types: list, dict, set. You can change them directly without creating new objects."
                            }
                        },
                        {
                            "type": "tip",
                            "content": "Immutability has benefits: immutable objects are safer to pass around in code and can be used as dictionary keys."
                        }
                    ]
                },
                related_problems=[10]
            ),
            
            # ==================== OPERATORS LESSONS ====================
            Lesson(
                title="Arithmetic Operators",
                topic="operators",
                difficulty="easy",
                order=1,
                description="Master Python's mathematical operators",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Python supports all standard math operations plus some special ones like floor division and exponentiation."
                        },
                        {
                            "type": "code",
                            "content": "Basic Arithmetic",
                            "code_example": {
                                "language": "python",
                                "code": "# Basic operations\nprint(10 + 5)   # 15  (addition)\nprint(10 - 5)   # 5   (subtraction)\nprint(10 * 5)   # 50  (multiplication)\nprint(10 / 5)   # 2.0 (division - always returns float)\n\n# Special operations\nprint(17 // 5)  # 3   (floor division - rounds down)\nprint(17 % 5)   # 2   (modulo - remainder)\nprint(2 ** 10)  # 1024 (exponentiation)",
                                "explanation": "Python's // operator does floor division (rounds down), % gives the remainder, and ** does exponentiation."
                            }
                        },
                        {
                            "type": "code",
                            "content": "Order of Operations",
                            "code_example": {
                                "language": "python",
                                "code": "# Python follows PEMDAS order\nresult = 2 + 3 * 4\nprint(result)  # 14 (not 20!)\n\n# Use parentheses to control order\nresult = (2 + 3) * 4\nprint(result)  # 20\n\n# Exponentiation has highest precedence\nprint(2 * 3 ** 2)  # 18 (3**2 first, then *2)\nprint((2 * 3) ** 2)  # 36",
                                "explanation": "Order: Parentheses, Exponents, Multiplication/Division, Addition/Subtraction (left to right)"
                            }
                        }
                    ]
                },
                related_problems=[11, 12, 13]
            ),
            
            Lesson(
                title="Comparison and Logical Operators",
                topic="operators",
                difficulty="easy",
                order=2,
                description="Learn to compare values and combine conditions",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Comparison operators return True or False. Logical operators (and, or, not) combine multiple conditions."
                        },
                        {
                            "type": "code",
                            "content": "Comparison Operators",
                            "code_example": {
                                "language": "python",
                                "code": "x = 10\ny = 20\n\nprint(x == y)   # False (equal to)\nprint(x != y)   # True  (not equal to)\nprint(x < y)    # True  (less than)\nprint(x > y)    # False (greater than)\nprint(x <= 10)  # True  (less than or equal)\nprint(x >= 10)  # True  (greater than or equal)",
                                "explanation": "Use == to check equality (not =, which is for assignment). Comparisons always return True or False."
                            }
                        },
                        {
                            "type": "code",
                            "content": "Chaining Comparisons",
                            "code_example": {
                                "language": "python",
                                "code": "# Python allows chaining!\nage = 25\nprint(18 <= age <= 65)  # True\n\n# Equivalent to:\nprint(age >= 18 and age <= 65)  # True\n\n# Multiple chains\nscore = 85\nprint(0 <= score <= 100)  # True",
                                "explanation": "Python uniquely allows chaining comparisons like math notation. Very readable!"
                            }
                        },
                        {
                            "type": "code",
                            "content": "Logical Operators",
                            "code_example": {
                                "language": "python",
                                "code": "# AND - both must be True\nprint(True and True)    # True\nprint(True and False)   # False\n\n# OR - at least one must be True\nprint(True or False)    # True\nprint(False or False)   # False\n\n# NOT - reverses the boolean\nprint(not True)         # False\nprint(not False)        # True\n\n# Combined example\nage = 25\nhas_license = True\ncan_drive = age >= 16 and has_license\nprint(can_drive)  # True",
                                "explanation": "Use 'and' when all conditions must be true, 'or' when any condition can be true, 'not' to reverse."
                            }
                        }
                    ]
                },
                related_problems=[14, 15]
            ),
            
            # ==================== STRINGS LESSONS ====================
            Lesson(
                title="String Basics",
                topic="strings",
                difficulty="easy",
                order=1,
                description="Learn to create and manipulate strings in Python",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Strings are sequences of characters enclosed in quotes. Python treats single and double quotes the same."
                        },
                        {
                            "type": "code",
                            "content": "Creating Strings",
                            "code_example": {
                                "language": "python",
                                "code": "# Different ways to create strings\nname = 'Alice'  # Single quotes\nmessage = \"Hello, World!\"  # Double quotes\n\n# Multi-line strings\npoem = '''Roses are red\nViolets are blue\nPython is awesome\nAnd so are you!'''\n\nprint(poem)",
                                "explanation": "Use single or double quotes for simple strings. Triple quotes (''' or \"\"\") for multi-line strings."
                            }
                        },
                        {
                            "type": "code",
                            "content": "String Operations",
                            "code_example": {
                                "language": "python",
                                "code": "# Concatenation (joining)\nfirst = \"Hello\"\nlast = \"World\"\nfull = first + \" \" + last\nprint(full)  # Hello World\n\n# Repetition\nprint(\"Ha\" * 3)  # HaHaHa\n\n# Length\ntext = \"Python\"\nprint(len(text))  # 6\n\n# Case conversion\nprint(text.upper())  # PYTHON\nprint(text.lower())  # python",
                                "explanation": "Strings support +, *, len(), upper(), lower(), and many more operations."
                            }
                        }
                    ]
                },
                related_problems=[16, 17]
            ),
            
            Lesson(
                title="String Formatting",
                topic="strings",
                difficulty="medium",
                order=2,
                description="Master f-strings and string formatting techniques",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "F-strings (formatted string literals) are the modern, preferred way to format strings in Python. They're fast, readable, and powerful."
                        },
                        {
                            "type": "code",
                            "content": "F-String Basics",
                            "code_example": {
                                "language": "python",
                                "code": "name = \"Alice\"\nage = 25\n\n# F-string (prefix with f)\nmessage = f\"My name is {name} and I'm {age}\"\nprint(message)\n# My name is Alice and I'm 25\n\n# Can include expressions\nprint(f\"Next year I'll be {age + 1}\")\n# Next year I'll be 26\n\n# Can call functions\nprint(f\"LOUD NAME: {name.upper()}\")\n# LOUD NAME: ALICE",
                                "explanation": "F-strings start with 'f' and use {braces} to embed variables or expressions directly in the string."
                            }
                        },
                        {
                            "type": "code",
                            "content": "F-String Formatting",
                            "code_example": {
                                "language": "python",
                                "code": "# Number formatting\npi = 3.14159265\nprint(f\"Pi: {pi:.2f}\")  # Pi: 3.14\n\n# Padding and alignment\nname = \"Alice\"\nprint(f\"|{name:>10}|\")  # |     Alice| (right)\nprint(f\"|{name:<10}|\")  # |Alice     | (left)\nprint(f\"|{name:^10}|\")  # |  Alice   | (center)\n\n# Thousands separator\nbig_num = 1000000\nprint(f\"{big_num:,}\")  # 1,000,000",
                                "explanation": "F-strings support rich formatting: decimal places, padding, alignment, and more."
                            }
                        },
                        {
                            "type": "tip",
                            "content": "F-strings are faster and more readable than .format() or % formatting. Use them in Python 3.6+!"
                        }
                    ]
                },
                related_problems=[18, 19]
            ),
            
            # Add more lessons for remaining topics...
            # This is a comprehensive example. I'll add a few more key lessons:
            
            Lesson(
                title="Working with Lists",
                topic="data-structures",
                difficulty="easy",
                order=1,
                description="Learn Python's most versatile data structure",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Lists are ordered, mutable collections that can hold any type of data. They're one of Python's most useful data structures."
                        },
                        {
                            "type": "code",
                            "content": "Creating and Accessing Lists",
                            "code_example": {
                                "language": "python",
                                "code": "# Create a list\nfruits = [\"apple\", \"banana\", \"cherry\"]\nnumbers = [1, 2, 3, 4, 5]\nmixed = [1, \"hello\", 3.14, True]  # Can mix types!\n\n# Access elements (0-indexed)\nprint(fruits[0])   # apple (first)\nprint(fruits[-1])  # cherry (last)\nprint(fruits[-2])  # banana (second from end)\n\n# Slicing\nprint(numbers[1:4])  # [2, 3, 4]\nprint(numbers[:3])   # [1, 2, 3] (first 3)\nprint(numbers[2:])   # [3, 4, 5] (from index 2)",
                                "explanation": "Use square brackets [] to create lists. Access elements by index. Negative indices count from the end."
                            }
                        },
                        {
                            "type": "code",
                            "content": "Modifying Lists",
                            "code_example": {
                                "language": "python",
                                "code": "fruits = [\"apple\", \"banana\"]\n\n# Add elements\nfruits.append(\"cherry\")      # Add to end\nfruits.insert(1, \"blueberry\")  # Insert at index\nprint(fruits)  # ['apple', 'blueberry', 'banana', 'cherry']\n\n# Remove elements\nfruits.remove(\"banana\")  # Remove by value\npopped = fruits.pop()    # Remove and return last\nprint(fruits)   # ['apple', 'blueberry']\nprint(popped)   # cherry\n\n# Change elements\nfruits[0] = \"apricot\"\nprint(fruits)  # ['apricot', 'blueberry']",
                                "explanation": "Lists are mutable - you can add, remove, and change elements after creation."
                            }
                        }
                    ]
                },
                related_problems=[21, 22]
            ),
            
            Lesson(
                title="For Loops",
                topic="loops",
                difficulty="easy",
                order=1,
                description="Iterate over sequences with for loops",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "For loops let you repeat code for each item in a sequence (list, string, range, etc.). They're perfect for processing collections of data."
                        },
                        {
                            "type": "code",
                            "content": "Basic For Loops",
                            "code_example": {
                                "language": "python",
                                "code": "# Loop over a list\nfruits = [\"apple\", \"banana\", \"cherry\"]\nfor fruit in fruits:\n    print(fruit)\n# apple\n# banana\n# cherry\n\n# Loop over a string\nfor char in \"Python\":\n    print(char, end=\" \")  # P y t h o n\n\n# Loop with range\nfor i in range(5):\n    print(i, end=\" \")  # 0 1 2 3 4",
                                "explanation": "The variable after 'for' takes the value of each item in turn. Use range() to loop a specific number of times."
                            }
                        },
                        {
                            "type": "code",
                            "content": "Enumerate and Zip",
                            "code_example": {
                                "language": "python",
                                "code": "# enumerate() gives index and value\nfruits = [\"apple\", \"banana\", \"cherry\"]\nfor i, fruit in enumerate(fruits):\n    print(f\"{i}: {fruit}\")\n# 0: apple\n# 1: banana\n# 2: cherry\n\n# zip() combines multiple lists\nnames = [\"Alice\", \"Bob\", \"Charlie\"]\nages = [25, 30, 35]\nfor name, age in zip(names, ages):\n    print(f\"{name} is {age}\")\n# Alice is 25\n# Bob is 30\n# Charlie is 35",
                                "explanation": "enumerate() is great when you need both index and value. zip() pairs up elements from multiple sequences."
                            }
                        }
                    ]
                },
                related_problems=[31, 34]
            ),
            
            Lesson(
                title="Defining Functions",
                topic="functions",
                difficulty="easy",
                order=1,
                description="Create reusable code with functions",
                content={
                    "sections": [
                        {
                            "type": "text",
                            "content": "Functions are reusable blocks of code that perform specific tasks. They help organize code and avoid repetition."
                        },
                        {
                            "type": "code",
                            "content": "Basic Function Syntax",
                            "code_example": {
                                "language": "python",
                                "code": "# Define a function\ndef greet(name):\n    \"\"\"Print a greeting message\"\"\"\n    print(f\"Hello, {name}!\")\n\n# Call the function\ngreet(\"Alice\")  # Hello, Alice!\ngreet(\"Bob\")    # Hello, Bob!\n\n# Function with return value\ndef add(a, b):\n    \"\"\"Return the sum of two numbers\"\"\"\n    return a + b\n\nresult = add(5, 3)\nprint(result)  # 8",
                                "explanation": "Use 'def' to define functions. Functions can take parameters and return values with 'return'."
                            }
                        },
                        {
                            "type": "code",
                            "content": "Default Parameters",
                            "code_example": {
                                "language": "python",
                                "code": "def greet(name, greeting=\"Hello\"):\n    \"\"\"Greet with custom or default message\"\"\"\n    print(f\"{greeting}, {name}!\")\n\n# Use default\ngreet(\"Alice\")  # Hello, Alice!\n\n# Override default\ngreet(\"Bob\", \"Hi\")       # Hi, Bob!\ngreet(\"Charlie\", \"Hey\")  # Hey, Charlie!",
                                "explanation": "Parameters can have default values. If not provided when calling, the default is used."
                            }
                        },
                        {
                            "type": "tip",
                            "content": "Write docstrings (triple-quoted strings) to document what your functions do. Good documentation helps others (and future you!) understand your code."
                        }
                    ]
                },
                related_problems=[36, 37]
            ),
        ]

        for lesson in lessons:
            session.add(lesson)
        session.commit()
        print(f"Seeded {len(lessons)} lessons")


if __name__ == "__main__":
    seed()
