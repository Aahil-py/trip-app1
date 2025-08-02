from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Login route
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username").strip().lower()
        password = request.form.get("password").strip().lower()

        if username == "fearless boys" and password == "wonderla munar":
            return redirect(url_for("countdown"))
        else:
            return render_template("login.html", error="❌ Invalid username or password")

    return render_template("login.html")

# Countdown dashboard route
@app.route("/countdown")
def countdown():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
