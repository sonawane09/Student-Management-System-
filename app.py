from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
import os

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "change-this-secret-key")

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "student_db")
    )

@app.route("/")
def index():
    search = request.args.get("q", "").strip()
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    if search:
        cursor.execute(
            "SELECT * FROM students WHERE name LIKE %s OR email LIKE %s OR course LIKE %s ORDER BY id DESC",
            (f"%{search}%", f"%{search}%", f"%{search}%")
        )
    else:
        cursor.execute("SELECT * FROM students ORDER BY id DESC")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("index.html", students=students, search=search)

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        course = request.form.get("course", "").strip()
        if not name or not email or not course:
            flash("Name, email and course are required.", "error")
            return render_template("form.html", student=request.form, heading="Add Student")
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO students (name, email, phone, course) VALUES (%s, %s, %s, %s)",
                (name, email, phone, course)
            )
            conn.commit()
            flash("Student added successfully!", "success")
        except Error as e:
            flash(f"Could not add student: {e}", "error")
        finally:
            cursor.close()
            conn.close()
        return redirect(url_for("index"))
    return render_template("form.html", student={}, heading="Add Student")

@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
    student = cursor.fetchone()
    cursor.close()
    conn.close()
    if not student:
        flash("Student not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        values = (
            request.form.get("name", "").strip(),
            request.form.get("email", "").strip(),
            request.form.get("phone", "").strip(),
            request.form.get("course", "").strip(),
            student_id
        )
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE students SET name=%s, email=%s, phone=%s, course=%s WHERE id=%s",
                values
            )
            conn.commit()
            flash("Student details updated!", "success")
        except Error as e:
            flash(f"Could not update student: {e}", "error")
        finally:
            cursor.close()
            conn.close()
        return redirect(url_for("index"))
    return render_template("form.html", student=student, heading="Edit Student")

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash("Student deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
