import sys 
import os 
 
# Ensure project root is on sys.path so `from app...` imports work when running this script directly 
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) 
if PROJECT_ROOT not in sys.path: 
    sys.path.insert(0, PROJECT_ROOT) 
 
from sqlmodel import Session, SQLModel, select 
from app.database import engine 
from app.models import Problem 
 
 
def seed(): 
    print("Creating tables (if needed) and seeding problems...") 
    print("Using DB:", engine.url) 
    SQLModel.metadata.create_all(engine) 
    with Session(engine) as session: 
        existing = session.exec(select(Problem)).all() 
        if existing and len(existing) > 0: 
            print("Problems already seeded — skipping.") 
            return 
 
        problems = [
            # ==================== VARIABLES (5 problems) ====================
            Problem(
                title="Basic Variable Assignment",
                description="In Python, variables store references to values. When you assign one variable to another, Python copies the value at that moment. After running this code, the variable 'x' is reassigned to 10, but 'y' still holds the original value that was copied from 'x'. What value does 'y' print?",
                type="Multiple Choice",
                options={"choices": ["5", "10", "15", "Error"]},
                correct_answer="5",
                category="variables",
                difficulty="easy",
                language="python",
                code_example="x = 5\ny = x  # y gets a copy of x's value (5)\nx = 10  # x is reassigned, but y stays 5\nprint(y)  # What prints?",
            ),
            
            Problem(
                title="Variable Naming",
                description="Python has specific rules for naming variables. Valid names must start with a letter (a-z, A-Z) or underscore (_), can contain numbers after the first character, cannot contain hyphens or spaces, and cannot use reserved keywords like 'for', 'if', or 'class'. Which of the following follows Python's naming conventions and is valid?",
                type="Multiple Choice",
                options={"choices": ["2nd_value", "user-name", "total_count", "for"]},
                correct_answer="total_count",
                category="variables",
                difficulty="easy",
                language="python",
                code_example="# Valid variable names:\ntotal_count = 10  # ✓ Starts with letter, uses underscore\n_private = 5      # ✓ Starts with underscore\nvar123 = 'text'   # ✓ Numbers after first character\n\n# Invalid names:\n# 2nd_value  # ✗ Starts with number\n# user-name  # ✗ Contains hyphen\n# for = 5    # ✗ Reserved keyword",
            ),
            
            Problem(
                title="Multiple Assignment",
                description="Python supports tuple unpacking, which allows you to assign multiple variables in a single line. This is a concise way to initialize several variables at once. The values on the right are packed into a tuple and then unpacked into the variables on the left in order. What are the final values of a, b, and c after this code runs?",
                type="Short Answer",
                correct_answer="1, 2, 3",
                category="variables",
                difficulty="easy",
                language="python",
                code_example="# Multiple assignment using tuple unpacking\na, b, c = 1, 2, 3\n\n# This is equivalent to:\n# temp_tuple = (1, 2, 3)\n# a = temp_tuple[0]  # 1\n# b = temp_tuple[1]  # 2\n# c = temp_tuple[2]  # 3\n\nprint(a, b, c)  # What does this print?",
            ),
            
            Problem(
                title="Swap Variables",
                description="In most programming languages, swapping two variables requires a temporary third variable. However, Python's tuple unpacking feature allows you to swap values in a single elegant line without needing a temporary variable. Write a one-line expression that swaps the values of variables x and y using tuple unpacking.",
                type="Code",
                correct_answer="x, y = y, x",
                category="variables",
                difficulty="medium",
                language="python",
                code_example="# Traditional swap (requires temp variable):\nx = 5\ny = 10\ntemp = x\nx = y\ny = temp\n\n# Your task: Write a one-liner using tuple unpacking\nx = 5\ny = 10\n# Write your answer here\nprint(f'x={x}, y={y}')  # Should print x=10, y=5",
            ),
            
            Problem(
                title="Variable Scope Understanding",
                description="Python has function-level scope, meaning variables defined inside a function are local to that function and separate from global variables with the same name. When a function defines a variable with the same name as a global variable, it creates a new local variable that shadows the global one within the function's scope. What does the final print statement output?",
                type="Multiple Choice",
                options={"choices": ["10", "5", "Error", "None"]},
                correct_answer="10",
                category="variables",
                difficulty="medium",
                language="python",
                code_example="x = 10  # Global variable\n\ndef func():\n    x = 5  # Local variable (shadows global x)\n    print(x)  # Prints local x: 5\n\nfunc()  # Calls function\nprint(x)  # Prints global x - what value?",
            ),
            
            # ==================== TYPES (5 problems) ====================
            Problem(
                title="Type Function",
                description="Python provides a built-in function to check an object's type. What function returns the type?",
                type="Short Answer",
                correct_answer="type()",
                category="types",
                difficulty="easy",
                language="python",
                code_example="x = 42\nresult = _____(x)\nprint(result)  # <class 'int'>",
            ),
            
            Problem(
                title="Type Conversion",
                description="Converting between types is common in Python. What does int('42') return?",
                type="Multiple Choice",
                options={"choices": ["42 as integer", "42 as string", "Error", "42.0"]},
                correct_answer="42 as integer",
                category="types",
                difficulty="easy",
                language="python",
                code_example="result = int('42')\nprint(type(result))  # ?",
            ),
            
            Problem(
                title="Float Division",
                description="Python has two division operators. What type does the expression 10 / 3 return?",
                type="Multiple Choice",
                options={"choices": ["int", "float", "str", "Error"]},
                correct_answer="float",
                category="types",
                difficulty="easy",
                language="python",
                code_example="result = 10 / 3\nprint(type(result))",
            ),
            
            Problem(
                title="Check Instance Type",
                description="Write a one-liner using isinstance() to check if variable x is an integer.",
                type="Code",
                correct_answer="isinstance(x, int)",
                category="types",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Mutable vs Immutable",
                description="Understanding mutability is key. Which of these types is mutable (can be changed after creation)?",
                type="Multiple Choice",
                options={"choices": ["int", "str", "tuple", "list"]},
                correct_answer="list",
                category="types",
                difficulty="medium",
                language="python",
                code_example="# Mutable: can modify in place\n# Immutable: cannot modify, must create new",
            ),
            
            # ==================== OPERATORS (5 problems) ====================
            Problem(
                title="Floor Division",
                description="The // operator performs floor division, rounding down to nearest integer. What is 17 // 5?",
                type="Short Answer",
                correct_answer="3",
                category="operators",
                difficulty="easy",
                language="python",
                code_example="result = 17 // 5\nprint(result)",
            ),
            
            Problem(
                title="Modulo Operator",
                description="The % operator returns the remainder of division. What is 17 % 5?",
                type="Short Answer",
                correct_answer="2",
                category="operators",
                difficulty="easy",
                language="python",
                code_example="result = 17 % 5\nprint(result)",
            ),
            
            Problem(
                title="Exponentiation",
                description="Python uses ** for exponentiation. What is 2 ** 10?",
                type="Short Answer",
                correct_answer="1024",
                category="operators",
                difficulty="easy",
                language="python",
                code_example="result = 2 ** 10\nprint(result)",
            ),
            
            Problem(
                title="Comparison Chaining",
                description="Python allows chaining comparisons. What does 1 < 2 < 3 evaluate to?",
                type="Multiple Choice",
                options={"choices": ["True", "False", "Error", "None"]},
                correct_answer="True",
                category="operators",
                difficulty="medium",
                language="python",
                code_example="result = 1 < 2 < 3\nprint(result)",
            ),
            
            Problem(
                title="Identity vs Equality",
                description="Write an expression using the 'is' operator to check if two variables reference the same object (not just equal values).",
                type="Code",
                correct_answer="a is b",
                category="operators",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            # ==================== STRINGS (5 problems) ====================
            Problem(
                title="String Method - Upper",
                description="Strings have many built-in methods. Which method converts 'hello' to 'HELLO'?",
                type="Short Answer",
                correct_answer="upper()",
                category="strings",
                difficulty="easy",
                language="python",
                code_example="text = 'hello'\nresult = text._____()\nprint(result)",
            ),
            
            Problem(
                title="String Slicing",
                description="String slicing uses [start:stop] syntax. What does 'python'[1:4] return?",
                type="Short Answer",
                correct_answer="yth",
                category="strings",
                difficulty="easy",
                language="python",
                code_example="s = 'python'\nresult = s[1:4]\nprint(result)",
            ),
            
            Problem(
                title="F-String Formatting",
                description="F-strings allow embedding expressions in strings. Write an f-string that formats name='Alice' into 'Hello, Alice!'",
                type="Code",
                correct_answer="f'Hello, {name}!'",
                category="strings",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="String Join",
                description="The join() method combines list elements into a string. What does ' '.join(['a', 'b', 'c']) return?",
                type="Short Answer",
                correct_answer="a b c",
                category="strings",
                difficulty="medium",
                language="python",
                code_example="words = ['a', 'b', 'c']\nresult = ' '.join(words)\nprint(result)",
            ),
            
            Problem(
                title="String Split",
                description="Write a one-liner that splits the string 'apple,banana,cherry' by commas into a list.",
                type="Code",
                correct_answer="text.split(',')",
                category="strings",
                difficulty="easy",
                language="python",
                code_example="",
            ),
            
            # ==================== DATA STRUCTURES (5 problems) ====================
            Problem(
                title="List Indexing",
                description="Python supports negative indexing where -1 is the last element. What does [1,2,3,4,5][-2] return?",
                type="Short Answer",
                correct_answer="4",
                category="data-structures",
                difficulty="easy",
                language="python",
                code_example="lst = [1, 2, 3, 4, 5]\nresult = lst[-2]\nprint(result)",
            ),
            
            Problem(
                title="Dictionary Access",
                description="Which method safely gets a dictionary value with a default if key doesn't exist?",
                type="Multiple Choice",
                options={"choices": ["d['key']", "d.get('key', default)", "d.fetch('key', default)", "d.retrieve('key', default)"]},
                correct_answer="d.get('key', default)",
                category="data-structures",
                difficulty="easy",
                language="python",
                code_example="d = {'a': 1, 'b': 2}\nvalue = d.___('c', 0)",
            ),
            
            Problem(
                title="Set Operations",
                description="Sets support mathematical operations. What does {1,2,3} & {2,3,4} return (intersection)?",
                type="Short Answer",
                correct_answer="{2, 3}",
                category="data-structures",
                difficulty="medium",
                language="python",
                code_example="set1 = {1, 2, 3}\nset2 = {2, 3, 4}\nresult = set1 & set2\nprint(result)",
            ),
            
            Problem(
                title="Dictionary from Lists",
                description="Write a one-liner using zip() and dict() to create a dictionary from keys=['a','b'] and values=[1,2].",
                type="Code",
                correct_answer="dict(zip(keys, values))",
                category="data-structures",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Tuple Unpacking",
                description="Tuples can be unpacked into variables. After point = (3, 4), write a line to unpack into x and y.",
                type="Code",
                correct_answer="x, y = point",
                category="data-structures",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            # ==================== ADVANCED (5 problems) ====================
            Problem(
                title="Extended Unpacking",
                description="Extended unpacking with * collects middle elements. In a, *b, c = [1,2,3,4,5], what is len(b)?",
                type="Multiple Choice",
                options={"choices": ["2", "3", "4", "5"]},
                correct_answer="3",
                category="advanced",
                difficulty="hard",
                language="python",
                code_example="a, *b, c = [1, 2, 3, 4, 5]\nprint(len(b))",
            ),
            
            Problem(
                title="Walrus Operator",
                description="The walrus operator := assigns and returns a value in one expression. It's useful in conditions.",
                type="Multiple Choice",
                options={"choices": ["Python 2.7", "Python 3.6", "Python 3.8", "Python 3.10"]},
                correct_answer="Python 3.8",
                category="advanced",
                difficulty="medium",
                language="python",
                code_example="# if (n := len(data)) > 10:\n#     print(f'List is too long ({n} elements)')",
            ),
            
            Problem(
                title="Transpose Matrix",
                description="Write a one-liner using zip() and * unpacking to transpose a 2D matrix (swap rows and columns).",
                type="Code",
                correct_answer="list(zip(*matrix))",
                category="advanced",
                difficulty="hard",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Ternary Operator",
                description="Write a ternary expression that assigns 'even' to result if x is even, else 'odd'.",
                type="Code",
                correct_answer="'even' if x % 2 == 0 else 'odd'",
                category="advanced",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Any and All",
                description="The all() function checks if all elements are truthy. What does all([True, True, False]) return?",
                type="Multiple Choice",
                options={"choices": ["True", "False", "None", "Error"]},
                correct_answer="False",
                category="advanced",
                difficulty="medium",
                language="python",
                code_example="result = all([True, True, False])\nprint(result)",
            ),
            
            # ==================== LOOPS (5 problems) ====================
            Problem(
                title="Range Function",
                description="range(start, stop) generates numbers from start to stop-1. How many numbers in range(3, 8)?",
                type="Multiple Choice",
                options={"choices": ["3", "4", "5", "6"]},
                correct_answer="5",
                category="loops",
                difficulty="easy",
                language="python",
                code_example="for i in range(3, 8):\n    print(i)\n# Prints: 3, 4, 5, 6, 7",
            ),
            
            Problem(
                title="Break Statement",
                description="The break statement exits a loop immediately. What does break do?",
                type="Multiple Choice",
                options={"choices": ["Skip current iteration", "Exit loop entirely", "Pause loop", "Restart loop"]},
                correct_answer="Exit loop entirely",
                category="loops",
                difficulty="easy",
                language="python",
                code_example="for i in range(10):\n    if i == 5:\n        break\n    print(i)",
            ),
            
            Problem(
                title="Continue Statement",
                description="The continue statement skips to the next iteration. What gets printed?",
                type="Multiple Choice",
                options={"choices": ["0 2 4", "1 3 5", "0 1 2 3 4 5", "Nothing"]},
                correct_answer="0 2 4",
                category="loops",
                difficulty="medium",
                language="python",
                code_example="for i in range(6):\n    if i % 2 == 1:\n        continue\n    print(i)",
            ),
            
            Problem(
                title="Enumerate Function",
                description="Write a for loop using enumerate() to iterate over items=['a','b','c'] getting both index and value.",
                type="Code",
                correct_answer="for i, item in enumerate(items):",
                category="loops",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="While Loop Condition",
                description="While loops run until condition is False. How many times does this loop run?",
                type="Short Answer",
                correct_answer="5",
                category="loops",
                difficulty="easy",
                language="python",
                code_example="x = 0\nwhile x < 5:\n    print(x)\n    x += 1",
            ),
            
            # ==================== FUNCTIONS (5 problems) ====================
            Problem(
                title="Function Return",
                description="The return statement exits a function and returns a value. What gets printed?",
                type="Multiple Choice",
                options={"choices": ["3", "4", "7", "Done"]},
                correct_answer="7",
                category="functions",
                difficulty="easy",
                language="python",
                code_example="def add(a, b):\n    return a + b\n    print('Done')\nprint(add(3, 4))",
            ),
            
            Problem(
                title="Default Arguments",
                description="Write a function signature for greet(name, greeting) where greeting defaults to 'Hello'.",
                type="Code",
                correct_answer="def greet(name, greeting='Hello'):",
                category="functions",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Lambda Function",
                description="Lambda functions are anonymous one-line functions. Write a lambda that doubles its input.",
                type="Code",
                correct_answer="lambda x: x * 2",
                category="functions",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Args and Kwargs",
                description="*args collects positional arguments into a tuple. What type is args inside the function?",
                type="Multiple Choice",
                options={"choices": ["list", "tuple", "dict", "set"]},
                correct_answer="tuple",
                category="functions",
                difficulty="medium",
                language="python",
                code_example="def func(*args):\n    print(type(args))",
            ),
            
            Problem(
                title="Recursion Base Case",
                description="Recursive functions call themselves. What is the base case in this factorial function?",
                type="Multiple Choice",
                options={"choices": ["n == 0", "n == 1", "n < 0", "Both n == 0 and n == 1"]},
                correct_answer="Both n == 0 and n == 1",
                category="functions",
                difficulty="hard",
                language="python",
                code_example="def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)",
            ),
            
            # ==================== COMPREHENSIONS (5 problems) ====================
            Problem(
                title="List Comprehension Basics",
                description="Write a list comprehension that creates a list of squares for numbers 0 through 4.",
                type="Code",
                correct_answer="[x**2 for x in range(5)]",
                category="comprehensions",
                difficulty="easy",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="List Comprehension with Condition",
                description="Write a list comprehension to get only even numbers from range(10).",
                type="Code",
                correct_answer="[x for x in range(10) if x % 2 == 0]",
                category="comprehensions",
                difficulty="easy",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Dictionary Comprehension",
                description="Write a dict comprehension to create {0:0, 1:1, 2:4, 3:9, 4:16} mapping numbers to their squares.",
                type="Code",
                correct_answer="{x: x**2 for x in range(5)}",
                category="comprehensions",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Nested Comprehension",
                description="Write a list comprehension to flatten matrix = [[1,2,3], [4,5,6]] into [1,2,3,4,5,6].",
                type="Code",
                correct_answer="[item for sublist in matrix for item in sublist]",
                category="comprehensions",
                difficulty="hard",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Set Comprehension",
                description="Write a set comprehension to get unique lengths of words in ['cat', 'dog', 'bird', 'fish'].",
                type="Code",
                correct_answer="{len(word) for word in words}",
                category="comprehensions",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            # ==================== OOP (5 problems) ====================
            Problem(
                title="Class Constructor",
                description="What special method is used as a constructor in Python classes?",
                type="Short Answer",
                correct_answer="__init__",
                category="oop",
                difficulty="easy",
                language="python",
                code_example="class Person:\n    def _____(self, name):\n        self.name = name",
            ),
            
            Problem(
                title="Instance vs Class Variables",
                description="Where should you define a variable shared by all instances of a class?",
                type="Multiple Choice",
                options={"choices": ["Inside __init__", "At class level", "Inside methods", "In __new__"]},
                correct_answer="At class level",
                category="oop",
                difficulty="medium",
                language="python",
                code_example="class Counter:\n    # Class variable here\n    count = 0\n    \n    def __init__(self):\n        # Instance variable here\n        self.value = 0",
            ),
            
            Problem(
                title="Inheritance Syntax",
                description="Write a class definition for Dog that inherits from Animal.",
                type="Code",
                correct_answer="class Dog(Animal):",
                category="oop",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="String Representation",
                description="What special method should you define to customize how an object is printed?",
                type="Multiple Choice",
                options={"choices": ["__str__", "__print__", "__repr__", "__show__"]},
                correct_answer="__str__",
                category="oop",
                difficulty="medium",
                language="python",
                code_example="class Person:\n    def _____(self):\n        return f'Person({self.name})'",
            ),
            
            Problem(
                title="Method Types",
                description="What decorator is used to define a method that doesn't need access to instance or class?",
                type="Short Answer",
                correct_answer="@staticmethod",
                category="oop",
                difficulty="hard",
                language="python",
                code_example="class Math:\n    _____\n    def add(a, b):\n        return a + b",
            ),
            
            # ==================== ERROR HANDLING (5 problems) ====================
            Problem(
                title="Try-Except Keyword",
                description="What keyword is used to catch exceptions in Python?",
                type="Short Answer",
                correct_answer="except",
                category="error-handling",
                difficulty="easy",
                language="python",
                code_example="try:\n    x = 1 / 0\n_____:\n    print('Error!')",
            ),
            
            Problem(
                title="Finally Block",
                description="When does a finally block execute?",
                type="Multiple Choice",
                options={"choices": ["Only if no exception", "Only if exception occurs", "Always", "Never"]},
                correct_answer="Always",
                category="error-handling",
                difficulty="easy",
                language="python",
                code_example="try:\n    risky()\nexcept:\n    handle()\nfinally:\n    cleanup()  # Always runs",
            ),
            
            Problem(
                title="Raise Exception",
                description="Write a statement to raise a ValueError with message 'Invalid input'.",
                type="Code",
                correct_answer="raise ValueError('Invalid input')",
                category="error-handling",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Specific Exception",
                description="What's the exception type for dividing by zero?",
                type="Short Answer",
                correct_answer="ZeroDivisionError",
                category="error-handling",
                difficulty="medium",
                language="python",
                code_example="try:\n    x = 1 / 0\nexcept _____:\n    print('Cannot divide by zero')",
            ),
            
            Problem(
                title="Multiple Exceptions",
                description="Write an except clause that catches both ValueError and TypeError.",
                type="Code",
                correct_answer="except (ValueError, TypeError):",
                category="error-handling",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            # ==================== FILE HANDLING (5 problems) ====================
            Problem(
                title="Open File for Reading",
                description="What is the default mode when opening a file with open('file.txt')?",
                type="Multiple Choice",
                options={"choices": ["'r' (read)", "'w' (write)", "'a' (append)", "'x' (create)"]},
                correct_answer="'r' (read)",
                category="file-handling",
                difficulty="easy",
                language="python",
                code_example="f = open('file.txt')  # Default mode is ?",
            ),
            
            Problem(
                title="Context Manager",
                description="Write a with statement to open 'data.txt' for reading as variable f.",
                type="Code",
                correct_answer="with open('data.txt', 'r') as f:",
                category="file-handling",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Read Entire File",
                description="What method reads the entire file content as a single string?",
                type="Short Answer",
                correct_answer="read()",
                category="file-handling",
                difficulty="easy",
                language="python",
                code_example="with open('file.txt') as f:\n    content = f._____()",
            ),
            
            Problem(
                title="Read Lines as List",
                description="What method reads all lines from a file into a list?",
                type="Short Answer",
                correct_answer="readlines()",
                category="file-handling",
                difficulty="easy",
                language="python",
                code_example="with open('file.txt') as f:\n    lines = f._____()",
            ),
            
            Problem(
                title="Write to File",
                description="What mode should you use to open a file for writing (overwriting existing content)?",
                type="Multiple Choice",
                options={"choices": ["'r'", "'w'", "'a'", "'x'"]},
                correct_answer="'w'",
                category="file-handling",
                difficulty="easy",
                language="python",
                code_example="with open('file.txt', ___) as f:\n    f.write('Hello')",
            ),
            
            # ==================== MODULES (5 problems) ====================
            Problem(
                title="Import Module",
                description="Write an import statement to import the entire math module.",
                type="Code",
                correct_answer="import math",
                category="modules",
                difficulty="easy",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Import Specific Function",
                description="Write an import statement to import only sqrt from the math module.",
                type="Code",
                correct_answer="from math import sqrt",
                category="modules",
                difficulty="easy",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Import with Alias",
                description="Write an import statement to import numpy as np.",
                type="Code",
                correct_answer="import numpy as np",
                category="modules",
                difficulty="easy",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Module Name Check",
                description="What special variable equals '__main__' when a script is run directly?",
                type="Short Answer",
                correct_answer="__name__",
                category="modules",
                difficulty="medium",
                language="python",
                code_example="if _____ == '__main__':\n    main()",
            ),
            
            Problem(
                title="Import All",
                description="What syntax imports all functions from a module (not recommended)?",
                type="Multiple Choice",
                options={"choices": ["import module.*", "from module import *", "import * from module", "module.import_all()"]},
                correct_answer="from module import *",
                category="modules",
                difficulty="medium",
                language="python",
                code_example="# Not recommended practice\n_____ # imports everything",
            ),
            
            # ==================== ITERATORS & GENERATORS (5 problems) ====================
            Problem(
                title="Yield Keyword",
                description="What keyword is used to create a generator function?",
                type="Short Answer",
                correct_answer="yield",
                category="iterators-generators",
                difficulty="medium",
                language="python",
                code_example="def count_up():\n    i = 0\n    while True:\n        _____ i\n        i += 1",
            ),
            
            Problem(
                title="Generator vs List",
                description="What's the main advantage of generators over lists?",
                type="Multiple Choice",
                options={"choices": ["Faster execution", "Memory efficiency", "Easier syntax", "Better error handling"]},
                correct_answer="Memory efficiency",
                category="iterators-generators",
                difficulty="medium",
                language="python",
                code_example="# Generator: yields one at a time\n# List: stores all in memory",
            ),
            
            Problem(
                title="Next Function",
                description="What function gets the next item from an iterator?",
                type="Short Answer",
                correct_answer="next()",
                category="iterators-generators",
                difficulty="easy",
                language="python",
                code_example="it = iter([1, 2, 3])\nvalue = _____(it)",
            ),
            
            Problem(
                title="Generator Expression",
                description="Write a generator expression (not list comp) that yields squares of numbers 0-4.",
                type="Code",
                correct_answer="(x**2 for x in range(5))",
                category="iterators-generators",
                difficulty="medium",
                language="python",
                code_example="",
            ),
            
            Problem(
                title="Iter Function",
                description="What function converts a list into an iterator?",
                type="Short Answer",
                correct_answer="iter()",
                category="iterators-generators",
                difficulty="easy",
                language="python",
                code_example="my_list = [1, 2, 3]\nit = _____(my_list)",
            ),
            
            # ==================== DECORATORS (5 problems) ====================
            Problem(
                title="Decorator Syntax",
                description="What symbol is used to apply a decorator to a function?",
                type="Short Answer",
                correct_answer="@",
                category="decorators",
                difficulty="easy",
                language="python",
                code_example="_____decorator\ndef my_function():\n    pass",
            ),
            
            Problem(
                title="Property Decorator",
                description="What decorator converts a method into a read-only attribute?",
                type="Short Answer",
                correct_answer="@property",
                category="decorators",
                difficulty="medium",
                language="python",
                code_example="class Circle:\n    _____\n    def area(self):\n        return 3.14 * self.radius ** 2",
            ),
            
            Problem(
                title="Staticmethod Decorator",
                description="What decorator defines a method that doesn't need access to instance or class?",
                type="Short Answer",
                correct_answer="@staticmethod",
                category="decorators",
                difficulty="medium",
                language="python",
                code_example="class Math:\n    _____\n    def add(a, b):\n        return a + b",
            ),
            
            Problem(
                title="Classmethod Decorator",
                description="What decorator makes a method receive the class as first argument instead of instance?",
                type="Short Answer",
                correct_answer="@classmethod",
                category="decorators",
                difficulty="medium",
                language="python",
                code_example="class MyClass:\n    _____\n    def from_string(cls, data):\n        return cls(data)",
            ),
            
            Problem(
                title="Decorator Function Structure",
                description="A decorator is a function that takes a function and returns a function. What does a basic decorator return?",
                type="Multiple Choice",
                options={"choices": ["A string", "A modified function", "None", "A class"]},
                correct_answer="A modified function",
                category="decorators",
                difficulty="hard",
                language="python",
                code_example="def my_decorator(func):\n    def wrapper():\n        print('Before')\n        func()\n        print('After')\n    return wrapper  # Returns what?",
            ),
        ]
        
        for p in problems: 
            session.add(p) 
        session.commit() 
        print(f"Seeded {len(problems)} problems") 
 
 
if __name__ == "__main__": 
    seed()