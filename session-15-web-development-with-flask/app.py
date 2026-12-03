# Save as app.py and run with: uv run app.py

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Welcome to the Flask App</h1>
    <h2>This app was built in session 15</h2>
    <p><a href="/about">About this app</a></p>
    """


@app.route("/about")
def about():
    return """
    <h1>About</h1>
    <p>Hello, this is a Flask application.</p>
    <p><a href="/">Back to home</a></p>
    """


if __name__ == "__main__":
    # Port 5000 is taken by the AirPlay Receiver on macOS
    app.run(debug=True, port=5001)