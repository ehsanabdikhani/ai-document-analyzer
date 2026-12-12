import sqlite3

def db_initialize(path):

    conn = sqlite3.connect(path)
    cursor = conn.cursor()
