from flask import Flask, render_template, request, redirect
from datetime import datetime
import os
import json
import uuid

app = Flask(__name__)

DATA_DIR = os.environ.get("DATA_DIR", os.path.join(os.path.dirname(__file__), "docker-data"))
DATA_FILE = os.path.join(DATA_DIR, "tasks.json")

os.makedirs(DATA_DIR, exist_ok=True)
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([], f, indent=2)

def load_tasks():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)

@app.route("/", methods=["GET"])
def index():
    tasks = load_tasks()
    iu_tasks = [t for t in tasks if t.get("category") == "Important & Urgent"]
    inu_tasks = [t for t in tasks if t.get("category") == "Important & Not Urgent"]
    niu_tasks = [t for t in tasks if t.get("category") == "Not Important & Urgent"]
    ninu_tasks = [t for t in tasks if t.get("category") == "Not Important & Not Urgent"]

    return render_template(
        "index.html",
        iu_tasks=iu_tasks,
        inu_tasks=inu_tasks,
        niu_tasks=niu_tasks,
        ninu_tasks=ninu_tasks
    )

@app.route("/add", methods=["POST"])
def add_task():
    tasks = load_tasks()
    tasks.append({
        "_id": str(uuid.uuid4())[:8],
        "title": request.form.get("title"),
        "description": request.form.get("description"),
        "category": request.form.get("category"),
        "completed": False,
        "creationDate": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    save_tasks(tasks)
    return redirect("/")

@app.route("/update/<task_id>", methods=["POST"])
def update_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["_id"] == task_id:
            t["completed"] = not t.get("completed", False)
            break
    save_tasks(tasks)
    return redirect("/")

@app.route("/delete/<task_id>", methods=["POST"])
def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t["_id"] != task_id]
    save_tasks(tasks)
    return redirect("/")

if __name__ == "__main__":
    PORT = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=PORT, debug=True)
