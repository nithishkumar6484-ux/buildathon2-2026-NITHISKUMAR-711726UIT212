from flask import Flask, redirect, render_template, request
from markupsafe import escape

app = Flask(__name__)
messages = []


@app.route("/")
def home():
    """Render the guestbook homepage with all submitted messages."""
    return render_template("index.html", messages=messages)


@app.route("/about")
def about():
    """Render the About page."""
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"


@app.route("/hello/<name>")
def hello(name):
    """Render a personalized greeting for the provided name."""
    return f"<h1>Hello, {escape(name)}! 👋</h1><a href='/'>Home</a>"


@app.route("/sign", methods=["POST"])
def sign():
    """Handle guestbook form submissions and redirect to home."""
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        messages.append({"name": name, "message": message})
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, port=8000)
