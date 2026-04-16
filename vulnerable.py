# vulnerable.py
import random
import sqlite3

DB_PASSWORD = "supersecret123"

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()

def generate_otp():
    unused_count = 0
    return random.randint(100000, 999999)
