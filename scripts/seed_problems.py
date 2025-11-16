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
            # MCQ example
            Problem(
                title="1+1",
                description="Choose the correct answer",
                type="mcq",
                options={"choices": ["1", "2", "3"]},
                correct_answer="2",
                category="math",
                difficulty="easy",
                language="python",
                starter_code=None,
            ),
            # Short answer examples
            Problem(
                title="Reverse 'abc'",
                description="Reverse the string 'abc'",
                type="short",
                correct_answer="cba",
                category="strings",
                difficulty="easy",
                language="python",
                starter_code="def reverse_string(s):\n    # Your code here\n    pass",
            ),
            Problem(
                title="Capitalize 'hello'",
                description="Capitalize the word 'hello'",
                type="short",
                correct_answer="Hello",
                category="strings",
                difficulty="easy",
                language="python",
                starter_code="def capitalize(s):\n    # Your code here\n    pass",
            ),
        ]
        for p in problems:
            session.add(p)
        session.commit()
        print(f"Seeded {len(problems)} problems")


if __name__ == "__main__":
    seed()
