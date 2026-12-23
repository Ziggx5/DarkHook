import sqlite3
import time
from python_modules.darkhook import get_local_directory

def get_database():
    return f"{get_local_directory()}/database.db"

def connect_db():
    database = sqlite3.connect(get_database())
    database.execute("PRAGMA journal_mode=WAL")

    database.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time REAL NOT NULL,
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
            heartbeat REAL
        )
    """)

    database.commit()

    print("connected")

    return database

def add_event(database, ip, service, port, username = None, password = None, data = None):
    database.execute(
        "INSERT INTO events(time, ip, service, port, username, password, data)"
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
    (time.time(), ip, service, port, username, password, data)
    )

    database.commit()

    print("event added")

def heartbeat(database):
    database.execute(
        "INSERT INTO status (id, heartbeat) VALUES (1, ?)"
        "ON CONFLICT (id) DO UPDATE SET heartbeat = excluded.heartbeat",
        (time.time(),),
    )
    database.commit()