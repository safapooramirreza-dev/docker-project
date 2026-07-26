from flask import Flask
import os
import psycopg2

app = Flask(__name__)

@app.route("/")
def home():
    db = os.getenv("DB_HOST")

    return f"Hello Docker! Database host is {db}"


@app.route("/health")
def health():
    return "OK"


app.run(host="0.0.0.0", port=5000)
