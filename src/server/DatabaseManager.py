from src.server import FileManager, Config
from contextlib import closing
import sqlite3

def connect_user(uuid: str, password: str):
    pass

def create_user(uid, name, password):

    with closing(sqlite3.connect(FileManager.database_path, timeout=10.0)) as db:
        db.execute("""
            INSERT INTO players
            (uuid, name, password, fish, gear) VALUES (?, ?, ?, ?, ?)
        """,
        (
            uid, name, password,
            Config.starterpack["fish"],
            Config.starterpack["gear"]
        ))

def register_database():

    with closing(sqlite3.connect(FileManager.database_path, timeout=10.0)) as db:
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