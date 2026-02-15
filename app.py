from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mysqlworld@123",
    database="college_notice"
)

# READ + CREATE (Home Page)
@app.route("/", methods=["GET", "POST"])
def index():
    cursor = db.cursor()

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]

        cursor.execute(
            "INSERT INTO notices (title, description) VALUES (%s, %s)",
            (title, description)
        )
        db.commit()
        return redirect(url_for("index"))

    cursor.execute("SELECT * FROM notices ORDER BY created_at DESC")
    notices = cursor.fetchall()
    return render_template("index.html", notices=notices)

# UPDATE
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    cursor = db.cursor()

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]

        cursor.execute(
            "UPDATE notices SET title=%s, description=%s WHERE id=%s",
            (title, description, id)
        )
        db.commit()
        return redirect(url_for("index"))

    cursor.execute("SELECT * FROM notices WHERE id=%s", (id,))
    notice = cursor.fetchone()
    return render_template("edit.html", notice=notice)

# DELETE
@app.route("/delete/<int:id>")
def delete(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM notices WHERE id=%s", (id,))
    db.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
