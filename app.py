from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return 'Demo SQL Injection - Solo para laboratorio'

@app.route('/user')
def user():
    user_id = request.args.get('id', '')

    conn = sqlite3.connect('users.db')
    cur = conn.cursor()

    # VULNERABILIDAD INTENCIONAL PARA DEMO GHAS/CODEQL
    query = "SELECT id, username FROM users WHERE id = '" + user_id + "'"
    result = cur.execute(query).fetchall()

    conn.close()
    return str(result)

if __name__ == '__main__':
    app.run(debug=True)
