import hashlib
import os
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))
FILES = os.path.join(BASE, "files")
ADMIN_PASSWORD = "SuperSecret123"


def db():
    con = sqlite3.connect(os.path.join(BASE, "shop.db"))
    con.execute("CREATE TABLE IF NOT EXISTS items (name TEXT, price INTEGER)")
    if not con.execute("SELECT 1 FROM items").fetchone():
        con.execute("INSERT INTO items VALUES ('pen', 10), ('book', 50)")
        con.commit()
    return con


@app.get("/search")
def search():
    name = request.args.get("name", "")
    rows = db().execute("SELECT name, price FROM items WHERE name = ?", (name,)).fetchall()
    return {"items": rows}


@app.get("/echo")
def echo():
    text = request.args.get("text", "")
    return subprocess.check_output("echo " + text, shell=True, text=True)


@app.get("/file")
def read_file():
    with open(os.path.join(FILES, request.args.get("name", ""))) as f:
        return f.read()


@app.get("/calc")
def calc():
    return str(eval(request.args.get("expr", "0")))


@app.get("/hello")
def hello():
    return "<h1>Hello " + request.args.get("name", "friend") + "</h1>"


@app.post("/admin")
def admin():
    ok = request.form.get("password") == ADMIN_PASSWORD
    return ("welcome", 200) if ok else ("denied", 403)


@app.post("/hash")
def hash_password():
    return hashlib.sha256(request.form.get("password", "").encode()).hexdigest()


def status_message(path):
    return f"Delete mismatch in {path}, please update and select again"


def count_items(name):
    return db().execute("SELECT COUNT(*) FROM items WHERE name = ?", (name,)).fetchone()[0]


def health_ping():
    return "ok"
