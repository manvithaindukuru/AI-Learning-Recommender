from flask import Flask, render_template, request, redirect, url_for, session, flash

from database import init_db
from auth import register_user, login_user
from recommender import analyze_student

app = Flask(__name__)
app.secret_key = "ai_learning_recommender_secret_key"

# Initialize Database
init_db()


# ==========================
# HOME PAGE
# ==========================
@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# REGISTER
# ==========================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        success, message = register_user(
            name,
            email,
            password
        )

        if success:
            flash("Registration Successful! Please Login.", "success")
            return redirect(url_for("login"))

        flash(message, "danger")

    return render_template("register.html")


# ==========================
# LOGIN
# ==========================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = login_user(email, password)

        if user:

            session["user_id"] = user["id"]
            session["name"] = user["name"]

            return redirect(url_for("dashboard"))

        flash("Invalid Email or Password", "danger")

    return render_template("login.html")


# ==========================
# DASHBOARD
# ==========================
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    result = None

    if request.method == "POST":

        try:

            math = int(request.form["math"])
            science = int(request.form["science"])
            english = int(request.form["english"])
            physics = int(request.form["physics"])
            chemistry = int(request.form["chemistry"])
            computer = int(request.form["computer"])

            scores = {
                "Math": math,
                "Science": science,
                "English": english,
                "Physics": physics,
                "Chemistry": chemistry,
                "Computer Science": computer
            }

            result = analyze_student(scores)

        except ValueError:
            flash("Please enter valid marks.", "danger")

    return render_template(
        "dashboard.html",
        name=session["name"],
        result=result
    )


# ==========================
# LOGOUT
# ==========================
@app.route("/logout")
def logout():

    session.clear()

    flash(
        "Logged out successfully.",
        "success"
    )

    return redirect(url_for("login"))


# ==========================
# MAIN
# ==========================
if __name__ == "__main__":
    app.run(debug=True)