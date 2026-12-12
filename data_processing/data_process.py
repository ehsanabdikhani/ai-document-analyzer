import sqlite3
import json


def db_initialize(db_path:str):

    with sqlite3.connect(db_path) as conn:
            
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
                data TEXT 
            )
        ''')


def add_to_db(json_j:str , db_path):

    with sqlite3.connect(db_path) as conn:
            
        cursor = conn.cursor()

        dic = json.loads(json_j)

        for p in dic["persons"]:

            cursor.execute(
            "INSERT OR REPLACE INTO persons (name, id, relations, data) VALUES (?, ?, ?, ?)",
            (
                p["name"],
                p.get("id", ""),
                json.dumps(p.get("relations", {}), ensure_ascii=False) if p.get("relations") else "",
                p.get("data", ""),
            ),
            )

        for c in dic["companies"]:
            cursor.execute(
            "INSERT OR REPLACE INTO companies (name, id, relations, sabt, data) VALUES (?, ?, ?, ?, ?)",
            (
                c["name"],
                c.get("id", ""),
                json.dumps(c.get("relations", {}), ensure_ascii=False) if c.get("relations") else "",
                c.get("sabt", ""),
                c.get("data", ""),
            ),
            )

        for e in dic["events"]:
            cursor.execute(
            "INSERT OR REPLACE INTO events (name, date, companies, data) VALUES (?, ?, ?, ?)",
            (
                e["name"],
                e.get("date", ""),
                json.dumps(e.get("companies", []), ensure_ascii=False),
                e.get("data", ""),
            ),
            )

        conn.commit()

db_initialize("a.db")