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
        existing_titles = {p.title for p in session.exec(select(Problem)).all()}


        problems = [
            Problem(
                title="Check Instance Type",
                description="Write a one-liner using isinstance() to check if variable x is an integer.",
                type="Code",
                category="types",
                difficulty="medium",
                language="python",
                code_example ="def check_type_int(x):\n  # Your code here",
                correct_answer=None,
                options=None,
                test_cases=[
                    {"args": [2], "expected": "True"},
                    {"args": [10], "expected": "True"},
                    {"args": ["string"], "expected": "False"},
                ]
            ),
            Problem(
                title="List Comprehension for Squares",
                description="Write a list comprehension that generates a list of squares (x**2) of even numbers from 0 to n-1. For example, if n=5, the result should be [0, 4, 16].",
                type="Code",
                category="loops",
                difficulty="medium",
                language="python",
                code_example ="def even_squares(n):\n  # Your code here",
                correct_answer=None,
                options=None,
                test_cases=[
                    {"args": [5], "expected": "[0, 4, 16]"},
                    {"args": [10], "expected": "[0, 4, 16, 36, 64]"},
                    {"args": [3], "expected": "[0, 4]"},
                                            
                ]
            ),
        ]

        added = 0
        for p in problems:
            if p.title not in existing_titles:
                session.add(p)
                added += 1
        session.commit()
        print(f"Seeded {added} new problems.")

if __name__ == "__main__":
    seed()