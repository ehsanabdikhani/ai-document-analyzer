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
                companies TEXT,
                data TEXT 
            )
        ''')


def add_to_db(json_j:str , db_path):

    with sqlite3.connect(db_path) as conn:
            
        cursor = conn.cursor()

        dic = json.loads(json_j)

        for p in dic["persons"]:

            cursor.execute(
            "INSERT OR REPLACE INTO person (name, id, relations, data) VALUES (?, ?, ?, ?)",
            (
                p["name"],
                p.get("id", ""),
                json.dumps(p.get("relations", {}), ensure_ascii=False) if p.get("relations") else "",
                p.get("data", ""),
            ),
            )

        for c in dic["companies"]:
            cursor.execute(
            "INSERT OR REPLACE INTO company (name, id, relations, sabt, data) VALUES (?, ?, ?, ?, ?)",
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
            "INSERT OR REPLACE INTO event (name, date, companies, data) VALUES (?, ?, ?, ?)",
            (
                e["name"],
                e.get("date", ""),
                json.dumps(e.get("companies", []), ensure_ascii=False),
                e.get("data", ""),
            ),
            )

        conn.commit()

def names(db_path:str):

    names = set()

    with sqlite3.connect(db_path) as conn:

        cursor = conn.cursor()

        for table in ["person", "company"]:
            cursor.execute(f"SELECT name FROM {table}")
            names.update(row[0] for row in cursor.fetchall() if row[0])

    return names

def entity_info(db_path , name):

    info = ""

    with sqlite3.connect(db_path) as conn:
    
            cursor = conn.cursor()
    
            for table in ["person", "company" , "event"]:
                if table == "event":
                    cursor.execute(
                        f"SELECT * FROM {table} WHERE companies LIKE ?",
                        (f"%{name}%",))
                else:
                    cursor.execute(f"SELECT * FROM {table} WHERE name = ?" , (name,))
                info += str(cursor.fetchall()) + "\n"
    
    return info

# db_initialize("a.db")

# with open("a.txt" , encoding="utf-8") as f:

#     add_to_db(f.read(),"a.db")

# print(names("a.db"))

# entity_info("a.db" , "شرکت سرمایه گذاری ایرانیان")