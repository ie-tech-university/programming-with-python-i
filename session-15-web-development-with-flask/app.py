# Save as app.py and run with: uv run app.py

from flask import Flask

app = Flask(__name__)

# TODO: @app.route("/") -> return welcome HTML
@app.route("/")
def home():
    return "<h1>Welcome to my Flask App!</h1>"

# TODO: @app.route("/about") -> return about info
@app.route("/about")
def about():
    return "<h1>About</h1><p>This is my first Flask application.</p>"

if __name__ == "__main__":
    app.run(debug=True, port=5001)
