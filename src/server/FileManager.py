from pathlib import Path
from contextlib import closing
import sqlite3, os, sys

src_path = Path(__file__).resolve().parent
resource_path = lambda relative_path :\
    os.path.join(
        sys._MEIPASS if hasattr(sys, "_MEIPASS")\
            else src_path,
        relative_path
    )

# Paths
database_path = resource_path("_database.db")
print(database_path)

def login(uuid: str, password: str):
    pass

def register_database():

    with closing(sqlite3.connect(database_path, timeout=10.0)) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS players (
                uuid TEXT,
                name TEXT,
                password TEXT,
                fish TEXT,
                gear TEXT
            )
        """)

        with db:
             db.execute("PRAGMA journal_mode=WAL")
    print("Successfully created the players table!")