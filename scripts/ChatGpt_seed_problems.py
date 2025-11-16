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

        # ---------------- MCQ ----------------

        Problem(
            title="What is the output of `print(2 ** 3)`?",
            description="Choose the correct answer",
            type="mcq",
            options={"choices": ["6", "8", "9", "16"]},
            correct_answer="8",
            category="python-basics",
            difficulty="easy",
            language="python",
            starter_code=None,
        ),
        Problem(
            title="Which data type is used to store true/false values?",
            description="Choose the correct answer",
            type="mcq",
            options={"choices": ["int", "str", "bool", "list"]},
            correct_answer="bool",
            category="python-basics",
            difficulty="easy",
            language="python",
            starter_code=None,
        ),
        Problem(
            title="What does this output? `x = [1, 2, 3]; x.append(4); print(x)`",
            description="Choose the correct answer",
            type="mcq",
            options={"choices": ["[1, 2, 3]", "[1, 2, 3, 4]", "[4, 1, 2, 3]", "[1, 4, 2, 3]"]},
            correct_answer="[1, 2, 3, 4]",
            category="lists",
            difficulty="easy",
            language="python",
            starter_code=None,
        ),
        Problem(
            title="Which of the following is a valid variable name?",
            description="Choose the correct answer",
            type="mcq",
            options={"choices": ["1variable", "_variable", "variable!", "var@iable"]},
            correct_answer="_variable",
            category="python-basics",
            difficulty="easy",
            language="python",
            starter_code=None,
        ),
        Problem(
            title="Select the correct lambda syntax",
            description="Choose the correct answer",
            type="mcq",
            options={"choices": ["lambda x: x * 2", "lambda(x): x * 2", "lambda x = 2: x * 2", "lambda: x * 2"]},
            correct_answer="lambda x: x * 2",
            category="functions",
            difficulty="medium",
            language="python",
            starter_code=None,
        ),

        # ---------------- SHORT (answers only) ----------------

        Problem(
            title="What is the output of len('hello')?",
            description="Return the length",
            type="short",
            correct_answer="5",
            category="strings",
            difficulty="easy",
            language="python",
            starter_code=None,
        ),
        Problem(
            title="What is the result of list(map(int, ['1','2','3']))?",
            description="Provide output",
            type="short",
            correct_answer="[1, 2, 3]",
            category="lists",
            difficulty="easy",
            language="python",
            starter_code=None,
        ),
        Problem(
            title="What is the output of list(range(3))?",
            description="Provide the resulting list",
            type="short",
            correct_answer="[0, 1, 2]",
            category="loops",
            difficulty="easy",
            language="python",
            starter_code=None,
        ),
        Problem(
            title="How do you create an empty dictionary?",
            description="Write Python syntax",
            type="short",
            correct_answer="{}",
            category="python-basics",
            difficulty="easy",
            language="python",
            starter_code=None,
        ),
        Problem(
            title="Count occurrences of 'a' in 'banana'",
            description="Write Python code",
            type="short",   # user writes output or single expression
            correct_answer="'banana'.count('a')",
            category="strings",
            difficulty="easy",
            language="python",
            starter_code="word = 'banana'\n# Count occurrences of 'a'\n",
        ),

        # ---------------- CODE (user must implement code) ----------------

        Problem(
            title="Reverse the list [1, 2, 3, 4]",
            description="Write Python code to reverse the list.",
            type="code",
            correct_answer="[4, 3, 2, 1]",
            category="lists",
            difficulty="easy",
            language="python",
            starter_code="my_list = [1, 2, 3, 4]\n# Write code to reverse the list",
        ),
        Problem(
            title="Write a function that returns the sum of all elements in a list",
            description="Complete the function",
            type="code",
            correct_answer="def sum_list(lst): return sum(lst)",
            category="functions",
            difficulty="medium",
            language="python",
            starter_code="def sum_list(lst):\n    # TODO: return sum of list\n    pass",
        ),
        Problem(
            title="Write Python code to check if a number is prime",
            description="Complete the is_prime function",
            type="code",
            correct_answer="def is_prime(n): return all(n % i != 0 for i in range(2, int(n**0.5)+1))",
            category="functions",
            difficulty="hard",
            language="python",
            starter_code="def is_prime(n):\n    # TODO: return True if n is prime\n    pass",
        ),
        Problem(
            title="Print all even numbers from 1–10",
            description="Write a simple loop",
            type="code",
            correct_answer="for i in range(1, 11):\n    if i % 2 == 0:\n        print(i)",
            category="loops",
            difficulty="easy",
            language="python",
            starter_code="# Print all even numbers from 1 to 10\n",
        ),
        Problem(
            title="Write a function to reverse a string",
            description="Implement reverse_string(s)",
            type="code",
            correct_answer="def reverse_string(s): return s[::-1]",
            category="functions",
            difficulty="medium",
            language="python",
            starter_code="def reverse_string(s):\n    # TODO: return reversed string\n    pass",
        ),
    ]

        
        for p in problems: 
            session.add(p) 
        session.commit() 
        print(f"Seeded {len(problems)} problems") 
 
 
if __name__ == "__main__": 
    seed()