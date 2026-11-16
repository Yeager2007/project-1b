import sqlite3
from database import DB_PATH

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("DELETE FROM jobs")

conn.commit()
conn.close()

print("Jobs table cleared.")