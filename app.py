"""
Beginner Project: To-Do Web App (Flask + HTML + CSS)

Run:
    pip install flask
    python app.py
Then open http://127.0.0.1:5000 in your browser.
"""

import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATA_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1


@app.route("/")
def index():
    tasks = load_tasks()
    filter_by = request.args.get("filter", "all")
    if filter_by == "active":
        shown = [t for t in tasks if not t["done"]]
    elif filter_by == "done":
        shown = [t for t in tasks if t["done"]]
    else:
        shown = tasks
    remaining = len([t for t in tasks if not t["done"]])
    return render_template(
        "index.html", tasks=shown, filter_by=filter_by, remaining=remaining
    )


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if title:
        tasks = load_tasks()
        tasks.append({"id": next_id(tasks), "title": title, "done": False})
        save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = not t["done"]
    save_tasks(tasks)
    return redirect(request.referrer or url_for("index"))


@app.route("/edit/<int:task_id>", methods=["POST"])
def edit(task_id):
    new_title = request.form.get("title", "").strip()
    if new_title:
        tasks = load_tasks()
        for t in tasks:
            if t["id"] == task_id:
                t["title"] = new_title
        save_tasks(tasks)
    return redirect(request.referrer or url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    tasks = [t for t in load_tasks() if t["id"] != task_id]
    save_tasks(tasks)
    return redirect(request.referrer or url_for("index"))


@app.route("/clear-completed", methods=["POST"])
def clear_completed():
    tasks = [t for t in load_tasks() if not t["done"]]
    save_tasks(tasks)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
