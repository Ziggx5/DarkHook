import sqlite3
import os
import time
from python_modules.darkhook import get_local_directory

def get_database():
    if os.path.exists(f"{get_local_directory()}/database.db"):
        return f"{get_local_directory()}/database.db"
    else:
        os.path.join(get_local_directory(), "database.db")
        return f"{get_local_directory()}/database.db"

def connect_db():
    database = sqlite3.connect(get_database())
    database.execute("PRAGMA journal_mode=WAL")

    database.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT NOT NULL,
            ip TEXT NOT NULL,
            service TEXT NOT NULL,
            port INTEGER NOT NULL,
            username TEXT,
            password TEXT,
            data TEXT
        )
    """)

    database.execute("""
        CREATE TABLE IF NOT EXISTS status (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            heartbeat TEXT
        )
    """)

    database.commit()

