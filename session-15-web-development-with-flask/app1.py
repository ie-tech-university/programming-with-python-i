# Exercise 1: Hello Flask
# Run with: uv run app1.py   then open http://127.0.0.1:5000 and http://127.0.0.1:5000/about

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Welcome to the Expense Tracker!</h1><p>Go to <a href='/about'>About</a>.</p>"


@app.route("/about")
def about():
    return "<h1>About</h1><p>A small Flask app built for Session XV of Programming with Python I.</p>"


if __name__ == "__main__":
    app.run(debug=True)
