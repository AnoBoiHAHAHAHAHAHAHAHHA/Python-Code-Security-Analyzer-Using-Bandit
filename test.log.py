# Simple Python Login System
# vulnerable_flask_app.py
# FOR SECURITY TOOL TESTING ONLY

from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # ❌ SQL Injection
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)

    result = cursor.fetchone()
    conn.close()

    if result:
        return "Login successful!"
    else:
        return "Invalid credentials."


@app.route("/ping")
def ping():
    host = request.args.get("host")

    # ❌ Command Injection
    output = os.popen(f"ping -c 1 {host}").read()

    return f"<pre>{output}</pre>"


@app.route("/read")
def read_file():
    filename = request.args.get("file")

    # ❌ Path Traversal
    with open(filename, "r") as f:
        return f.read()


@app.route("/eval")
def run():
    expression = request.args.get("expr")

    # ❌ Arbitrary Code Execution
    return str(eval(expression))


if __name__ == "__main__":
    app.run(debug=True)
