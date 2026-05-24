from flask import Flask
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

@app.route("/")
def home():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT 'Database connection successful!'")
        message = cur.fetchone()[0]
        cur.close()
        conn.close()
        return f"Hello from Flask! {message}"
    except Exception as e:
        return f"Error connecting to database: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
