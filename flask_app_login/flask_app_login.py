import hashlib
import sqlite3
from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)
db_name = 'test.db'

@app.route('/')
def index():
    return redirect(url_for('login_v2'))

@app.route('/delete/all', methods=['DELETE', 'GET'])
def delete_all():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("DELETE FROM USER_PLAIN")
    c.execute("DELETE FROM USER_HASH")
    conn.commit()
    conn.close()
    return "All test records deleted\n"

@app.route('/signup/v1', methods=['POST'])
def signup_v1():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS USER_PLAIN
                 (USERNAME TEXT PRIMARY KEY NOT NULL,
                  PASSWORD TEXT NOT NULL);''')
    conn.commit()
    try:
        c.execute("INSERT INTO USER_PLAIN (USERNAME, PASSWORD) VALUES (?, ?)",
                  (request.form['username'], request.form['password']))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return "username has been registered.\n"
    conn.close()
    return "signup success\n"

@app.route('/login/v1', methods=['POST'])
def login_v1():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("SELECT PASSWORD FROM USER_PLAIN WHERE USERNAME = ?", (request.form['username'],))
    records = c.fetchone()
    conn.close()
    if not records:
        return "Invalid username/password\n"
    if records[0] == request.form['password']:
        return "login success\n"
    return "Invalid username/password\n"

@app.route('/signup/v2', methods=['GET', 'POST'])
def signup_v2():
    if request.method == 'GET':
        return render_template('signup.html')
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS USER_HASH
                 (USERNAME TEXT PRIMARY KEY NOT NULL,
                  HASH TEXT NOT NULL);''')
    conn.commit()
    hash_value = hashlib.sha256(request.form['password'].encode()).hexdigest()
    try:
        c.execute("INSERT INTO USER_HASH (USERNAME, HASH) VALUES (?, ?)",
                  (request.form['username'], hash_value))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return "username has been registered.\n"
    conn.close()
    return "signup success\n"

@app.route('/login/v2', methods=['GET', 'POST'])
def login_v2():
    if request.method == 'GET':
        return render_template('login.html')
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("SELECT HASH FROM USER_HASH WHERE USERNAME = ?", (request.form['username'],))
    records = c.fetchone()
    conn.close()
    if not records:
        return "Invalid username/password\n"
    hash_value = hashlib.sha256(request.form['password'].encode()).hexdigest()
    if records[0] == hash_value:
        return "login success\n"
    return "Invalid username/password\n"

if __name__ == '__main__':
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS USER_PLAIN
                 (USERNAME TEXT PRIMARY KEY NOT NULL, PASSWORD TEXT NOT NULL);''')
    c.execute('''CREATE TABLE IF NOT EXISTS USER_HASH
                 (USERNAME TEXT PRIMARY KEY NOT NULL, HASH TEXT NOT NULL);''')
    conn.commit()
    conn.close()
    app.run(host='0.0.0.0', port=5556, ssl_context='adhoc', threaded=False)
