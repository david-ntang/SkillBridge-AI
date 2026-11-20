
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "skillbridge.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_db_connection()

    try:
        # Create the learning goals table if it does not exist.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS learning_goals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Add the completed column to existing databases safely.
        columns = connection.execute(
            "PRAGMA table_info(learning_goals)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        if "completed" not in column_names:
            connection.execute("""
                ALTER TABLE learning_goals
                ADD COLUMN completed INTEGER NOT NULL DEFAULT 0
            """)

        # Create the tasks table.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                goal_id INTEGER,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                completed INTEGER DEFAULT 0,
                due_date TEXT,
                priority TEXT DEFAULT 'Medium',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (goal_id) REFERENCES learning_goals(id)
            )
        """)

        # Create the study notes table.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create the learning resources table.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS resources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                url TEXT NOT NULL,
                description TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create the assessment results table.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS assessment_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                learner_id TEXT,
                assessment_level TEXT NOT NULL,
                total_questions INTEGER NOT NULL,
                total_score REAL NOT NULL,
                percentage REAL NOT NULL,
                mcq_score REAL DEFAULT 0,
                coding_score REAL DEFAULT 0,
                subjective_score REAL DEFAULT 0,
                details_json TEXT DEFAULT '{}',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()
        print("SkillBridge AI database initialized successfully.")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def check_assessment_table():
    connection = get_db_connection()

    try:
        tables = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'assessment_results'
        """).fetchone()

        if tables:
            print("Assessment results table exists successfully.")
        else:
            print("Assessment results table was not found.")

    finally:
        connection.close()
