from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

# Concepts Guide, Section 3: Templates Without Files
FORM = """
<form method="post">
    <input name="name" placeholder="Name">
    <input name="email" placeholder="Email">
    <button type="submit">Submit</button>
</form>
"""


# Concepts Guide, Section 4: Forms and POST Requests
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template_string(FORM)

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if not name:
        return "Name is required.", 400
    if not email:
        return "Email is required.", 400

    return redirect(url_for("success"))


# Exercise Notebook, Exercise 6: Form + Redirect Flow
@app.route("/success")
def success():
    return "Success!"


# Concepts Guide, Section 1: Running the Development Server
if __name__ == "__main__":
    app.run(debug=True, port=5001)
