from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Hardcoded login (for learning only — never do this in real apps)
VALID_USERNAME = "admin"
VALID_PASSWORD = "breadfruit"


@app.route("/")
def login_page():
    return render_template("login.html", message=None)


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        return redirect(url_for("success"))

    return render_template("login.html", message="LOGIN FAILED")


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)
