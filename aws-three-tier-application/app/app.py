
from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME", "appdb"),
        port=3306
    )

@app.route("/")
def home():
    return """
    <h1>AWS Three-Tier Application</h1>
    <p>Flask application is running successfully!</p>
    <p><a href="/users">View Users</a></p>
    <form action="/add-user" method="POST">
        <input type="text" name="name" placeholder="Enter name" required>
        <input type="email" name="email" placeholder="Enter email" required>
        <button type="submit">Add User</button>
    </form>
    """

@app.route("/health")
def health():
    return jsonify(status="UP"), 200

@app.route("/users")
def users():
    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM project_users ORDER BY id DESC")
        records = cursor.fetchall()
        return jsonify(records), 200
    except mysql.connector.Error as error:
        app.logger.exception("Database query failed")
        return jsonify(error="Database query failed"), 500
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

@app.route("/add-user", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if not name or not email:
        return "Name and email are required", 400

    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO project_users (name, email) VALUES (%s, %s)",
            (name, email)
        )
        connection.commit()
        return '<p>User added successfully!</p><a href="/users">View Users</a>', 201
    except mysql.connector.Error:
        app.logger.exception("Database insert failed")
        return "Could not save user", 500
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
