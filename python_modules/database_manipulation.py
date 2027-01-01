import sqlite3
import datetime
from python_modules.darkhook import get_database_path

def connect_db():
    database = sqlite3.connect(get_database_path())
    database.execute("PRAGMA journal_mode=WAL")

    database.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT NOT NULL,
            ip TEXT NOT NULL,
            service TEXT NOT NULL,
            port INTEGER NOT NULL,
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

    return database

def add_event(database, ip, service, port, data = None):
    database.execute(
        "INSERT INTO events(time, ip, service, port, data)"
        "VALUES (?, ?, ?, ?, ?)",
    (create_timestamp(), ip, service, port, data)
    )

    database.commit()

def heartbeat(database):
    database.execute(
        "INSERT INTO status (id, heartbeat) VALUES (1, ?)"
        "ON CONFLICT (id) DO UPDATE SET heartbeat = excluded.heartbeat",
        (create_timestamp(),),
    )
    database.commit()

def create_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def load_event(offset=0):
    database = connect_db()

    result = database.execute(
        "SELECT * FROM events ORDER BY id DESC LIMIT ? OFFSET ?",
        (10, offset),).fetchall()

    database.close()

    return result