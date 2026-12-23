from backend.database import get_all_sessions

sessions = get_all_sessions()

print("All Chat Sessions:")

for session in sessions:
    print(session)