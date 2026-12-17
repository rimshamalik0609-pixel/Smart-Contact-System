
from flask import Flask, render_template, request, redirect, url_for
from db_connect import connect_db

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        subject = request.form["subject"]
        message = request.form["message"]

        db = connect_db()

        db.execute("""
            INSERT INTO contacts (name, email, phone, subject, message)
            VALUES (?, ?, ?, ?, ?)
        """, (name, email, phone, subject, message))

        db.commit()
        db.close()

        return redirect(url_for("home", success="1"))

    db = connect_db()

    db = connect_db()

    contacts = db.execute(
        "SELECT * FROM contacts ORDER BY id ASC"
    ).fetchall()

    db.close()
    
    success = request.args.get("success")

    return render_template(
        "contact.html",
        contacts=contacts,
        success=success
    )


if __name__ == "__main__":
    app.run(debug=True)
