from backend.database import create_table
from backend.config.settings import DATABASE_PATH


create_table()

print("Database created successfully!")
print("Database location:", DATABASE_PATH)