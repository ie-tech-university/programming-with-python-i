from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Welcome to the Flask Budget App!</h1>"


@app.route("/about")
def about():
    return "<h2>About</h2><p>This app demonstrates Flask routes and web forms.</p>"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
