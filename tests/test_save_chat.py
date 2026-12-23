import sqlite3

from backend.database import create_table, save_chat
from backend.config.settings import DATABASE_PATH


create_table()

save_chat(
    session_id="session_001",
    question="How many casual leave days are available?",
    answer="12 casual leave days per calendar year.",
    sources=["leave_policy.txt"]
)

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()

cursor.execute(
    "SELECT * FROM chat_history WHERE session_id = ?",
    ("session_001",)
)

record = cursor.fetchone()

print("Saved record:")
print(record)

connection.close()