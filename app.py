from flask import Flask, render_template, request, redirect, url_for, flash, abort

app = Flask(__name__)

app.secret_key = "dev-only-not-for-production"

TASKS = []
NEXT_ID = 1

def find_task(task_id):
    return next((t for t in TASKS if t["id"] == task_id), None)

@app.route("/")
def index():
    pending = [t for t in TASKS if not t["done"]]
    done = [t for t in TASKS if t["done"]]
    return render_template("index.html", pending=pending, done=done, total=len(TASKS))

@app.route("/add", methods=["POST"])
def add():
    global NEXT_ID
    text = request.form.get("text", "").strip()
    if not text:
        flash("Please enter a task.", "error")
        return redirect(url_for("index"))
    if len(text) > 200:
        flash("Task is too long (max 200 chars).", "error")
        return redirect(url_for("index"))
    TASKS.append({
        "id": NEXT_ID,
        "text": text,
        "done": False,
    })
    NEXT_ID += 1
    flash(f"Added: {text}", "success")
    return redirect(url_for("index"))

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    task = find_task(task_id)
    if task is None:
        abort(404)
    task["done"] = not task["done"]
    flash("Task updated.", "success")
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    task = find_task(task_id)
    if task is None:
        abort(404)
    TASKS[:] = [t for t in TASKS if t["id"] != task_id]
    flash(f"Deleted: {task['text']}", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)