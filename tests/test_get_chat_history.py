from backend.database import create_table, save_chat, get_chat_history

create_table()

save_chat(
    session_id="session_002",
    question="What is the WFH policy?",
    answer="Employees need manager approval.",
    sources=["work_from_home_policy.txt"]
)

history = get_chat_history("session_002")

print("Chat History:")

for message in history:
    print(message)