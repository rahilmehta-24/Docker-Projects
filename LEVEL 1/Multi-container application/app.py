from flask import Flask
import sqlite3

app = Flask(__name__)

def get_db_connection():
    connection = sqlite3.connect('./data/test_db.sqlite')
    connection.row_factory = sqlite3.Row  # To access columns by name
    return connection

@app.route('/')
def hello_world():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT 'Hello, Docker!'")
    result = cursor.fetchone()
    connection.close()
    return str(result[0])

if __name__ == "__main__":
    app.run(host='0.0.0.0')
