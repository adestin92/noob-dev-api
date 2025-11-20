"""
Add created_at and updated_at columns to Problem table
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy import text
from datetime import datetime
from app.database import engine

def add_timestamp_columns():
    """Add created_at and updated_at columns to existing Problem table"""
    
    with engine.connect() as conn:
        try:
            # Check if columns already exist
            result = conn.execute(text("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_name='problem' 
                AND column_name IN ('created_at', 'updated_at')
            """))
            existing_columns = [row[0] for row in result]
            
            if 'created_at' not in existing_columns:
                print("Adding created_at column...")
                conn.execute(text("""
                    ALTER TABLE problem 
                    ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                """))
                conn.commit()
                print("✓ created_at column added")
            else:
                print("created_at column already exists")
            
            if 'updated_at' not in existing_columns:
                print("Adding updated_at column...")
                conn.execute(text("""
                    ALTER TABLE problem 
                    ADD COLUMN updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                """))
                conn.commit()
                print("✓ updated_at column added")
            else:
                print("updated_at column already exists")
            
            print("\n✅ Migration complete!")
            
        except Exception as e:
            print(f"❌ Error: {e}")
            conn.rollback()

if __name__ == "__main__":
    add_timestamp_columns()
