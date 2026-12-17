# Exercise 6: Form + Redirect Flow
# Run with: uv run app6.py   then open http://127.0.0.1:5000

from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

FORM_HTML = """
<h1>Sign up</h1>
{% if error %}<p style="color: red;">{{ error }}</p>{% endif %}
<form method="post">
  <label>Name <input name="name" value="{{ name }}"></label><br>
  <label>Email <input name="email" value="{{ email }}"></label><br>
  <button type="submit">Send</button>
</form>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        if name and email:
            return redirect(url_for("success"))
        error = "Both name and email are required."
        return render_template_string(FORM_HTML, error=error, name=name, email=email), 400

    return render_template_string(FORM_HTML, error=None, name="", email="")


@app.route("/success")
def success():
    return "Success!"


if __name__ == "__main__":
    app.run(debug=True)
