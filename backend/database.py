
import sqlite3
import json

from backend.config.settings import DATABASE_PATH


def create_table():
    """
    Create the chat history table if it does not exist.
    """

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            sources TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_chat(
    session_id: str,
    question: str,
    answer: str,
    sources: list[str]
):
    """
    Save a chat conversation in SQLite.
    """

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO chat_history
        (session_id, question, answer, sources)
        VALUES (?, ?, ?, ?)
        """,
        (
            session_id,
            question,
            answer,
            json.dumps(sources)
        )
    )

    connection.commit()
    connection.close()

def get_chat_history(session_id: str) -> list[dict]:
    """
    Retrieve all messages belonging to a session.
    """

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT question, answer, sources, created_at
        FROM chat_history
        WHERE session_id = ?
        ORDER BY id ASC
        """,
        (session_id,)
    )

    records = cursor.fetchall()
    connection.close()

    history = []

    for record in records:
        history.append({
            "question": record[0],
            "answer": record[1],
            "sources": json.loads(record[2]) if record[2] else [],
            "created_at": record[3]
        })

    return history

def get_all_sessions() -> list[dict]:
    """
    Retrieve all chat sessions with their latest activity.
    """

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            session_id,
            MIN(question) AS first_question,
            MAX(created_at) AS last_activity
        FROM chat_history
        GROUP BY session_id
        ORDER BY last_activity DESC
    """)

    records = cursor.fetchall()
    connection.close()

    sessions = []

    for record in records:
        sessions.append({
            "session_id": record[0],
            "title": record[1],
            "last_activity": record[2]
        })

    return sessions