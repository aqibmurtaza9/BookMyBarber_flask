print("Started")

from flask import Flask, render_template, request, redirect, url_for, flash
app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route("/")
def home():
    return "Hello Flask!"

@app.route("/index")
def index():
    
    users = [
        "Ali",
        "Ahmed",
        "Aqib"
    ]
         
    return render_template("index.html", name = "Aqib", users=users)


@app.route("/about")
def about():
    return "About page"


@app.route("/user/<int:id>")
def user(id):
    return f"User Id = {id}"



@app.route("/create", methods = ["GET"])
def create():
    return render_template("create.html")


@app.route("/create", methods = ["POST"])
def create_post():

    name = request.form["name"]
    email = request.form["email"]

    if not name:
        flash("Name is required.")
        return redirect(url_for("create"))

    if not email:
        flash("Email is required.")
        return redirect(url_for("create"))

    print("Name:", name)
    print("Email:", email)
    
    # return render_template("sucess.html", name=name, email=email)
    flash("Registration successful!")
    return redirect(url_for("success"))


@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    print("Running Flask")
    app.run(debug=True)