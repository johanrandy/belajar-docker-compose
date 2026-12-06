from flask import Flask, render_template, request, redirect
import os
import psycopg2

app = Flask(__name__)

def get_db_connection():
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "taskdb"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "rahasia")
    )
    return connection


@app.route("/")
def index():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT id, title, completed FROM tasks ORDER BY id")
    tasks = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form["title"].strip()

    if title:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO tasks (title) VALUES (%s)",
            (title,)
        )

        connection.commit()
        cursor.close()
        connection.close()

    return redirect("/")


@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET completed = NOT completed WHERE id = %s",
        (task_id,)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return redirect("/")


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))

    connection.commit()
    cursor.close()
    connection.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)