from flask import Flask, render_template, request
from utils.password_generator import generate_password

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    password = ""

    if request.method == "POST":

        length = int(request.form["length"])

        lowercase = "lowercase" in request.form
        uppercase = "uppercase" in request.form
        digits = "digits" in request.form
        symbols = "symbols" in request.form

        password = generate_password(
            length,
            lowercase,
            uppercase,
            digits,
            symbols
        )

    return render_template(
        "index.html",
        password=password
    )

if __name__ == "__main__":
    app.run(debug=True)