from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    # TODO: if the request is POST, read form values, validate them,
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        if name and email:
            return redirect(url_for("success"))
        error = "Name and email are required."
    html = """<!doctype html><html lang="en"><head><title>Contact form</title></head><body>
    {% if error %}<p role="alert">{{ error }}</p>{% endif %}
    <form method="post"><label>Name <input name="name" required></label>
    <label>Email <input type="email" name="email" required></label>
    <button type="submit">Submit</button></form></body></html>"""
    return render_template_string(html, error=error), 400 if error else 200
    # redirect to /success if valid, otherwise render an error message
    pass

@app.route("/success")
def success():
    return "Success!"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
