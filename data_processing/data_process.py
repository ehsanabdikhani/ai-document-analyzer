import sqlite3

conn = None
cursor = None

def db_initialize(path):

    conn = sqlite3.connect(path)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS person (
            name TEXT NOT NULL PRIMARY KEY,
            id TEXT,
            relations TEXT, 
            data TEXT 
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS company (
            name TEXT NOT NULL PRIMARY KEY,
            id TEXT,
            relations TEXT,
            sabt TEXT, 
            data TEXT 
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS event (
            name TEXT NOT NULL PRIMARY KEY,
            date TEXT,
            relations TEXT, 
            data TEXT 
        )
    ''')
