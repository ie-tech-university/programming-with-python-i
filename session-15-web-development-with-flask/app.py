# Save as app.py and run with: uv run app.py

from flask import Flask

app = Flask(__name__)

# TODO: @app.route("/") -> return welcome HTML
@app.route("/")
def home():
    return "<h1>Welcome!</h1><p>This is my first Flask app.</p>"

# TODO: @app.route("/about") -> return about info
@app.route("/about")
def return_info():
    return "<h1>About</h1><p>Built by Ella for Programming with Python I, Session 15.</p>"

if __name__ == "__main__":
    app.run(debug=True)
