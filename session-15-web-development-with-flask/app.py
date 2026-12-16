from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

FORM = """
<p>{{ error }}</p>
<form method="post">
    <input name="name" placeholder="Name">
    <input name="email" placeholder="Email">
    <button type="submit">Send</button>
</form>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    # TODO: if the request is POST, read form values, validate them,
    # redirect to /success if valid, otherwise render an error message
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()

        if name and email:
            return redirect(url_for("success"))

        return render_template_string(FORM, error="Name and email are required"), 400

    return render_template_string(FORM)

@app.route("/success")
def success():
    return "Success!"

if __name__ == "__main__":
    app.run(debug=True, port=5001)