from flask import Flask, render_template, request, session, redirect, url_for, flash
import json
import plotly.graph_objects as go
from plotly.offline import plot
import sqlite3
from flask_bcrypt import Bcrypt


# ---------------- APP SETUP ----------------
app = Flask(__name__)
app.secret_key = "your_secret_key_here"

bcrypt = Bcrypt(app)


# ---------------- DATABASE ----------------
def get_db():
    return sqlite3.connect("database.db")


# ---------------- LOAD COURSES ----------------
with open("data/courses.json") as f:
    COURSES = json.load(f)


# ---------------- HOME ----------------
@app.route("/")
def index():
    query = request.args.get("q", "").lower()
    category = request.args.get("category", "")
    difficulty = request.args.get("difficulty", "")

    filtered_courses = COURSES

    # SEARCH FILTER
    if query:
        filtered_courses = {
            cid: c for cid, c in filtered_courses.items()
            if query in c["name"].lower() or query in c["about"].lower()
        }

    # CATEGORY FILTER
    if category:
        filtered_courses = {
            cid: c for cid, c in filtered_courses.items()
            if c.get("category", "").lower() == category.lower()
        }

    # DIFFICULTY FILTER
    if difficulty:
        filtered_courses = {
            cid: c for cid, c in filtered_courses.items()
            if c.get("difficulty", "").lower() == difficulty.lower()
        }

    return render_template(
        "index.html",
        courses=filtered_courses,
        search=query,
        selected_category=category,
        selected_difficulty=difficulty
    )


# ---------------- COURSE DETAILS ----------------
@app.route("/course/<course_id>")
def course_details(course_id):
    course = COURSES.get(course_id)

    if not course:
        return "Course not found", 404

    # ===== COUNTRY BAR CHART =====
    countries = list(course["top_countries"].keys())
    students = list(course["top_countries"].values())

    fig = go.Figure(data=[go.Bar(x=countries, y=students)])

    fig.update_layout(
        title="Top 10 Countries — Students Enrolled",
        xaxis_title="Country",
        yaxis_title="Number of Students",
        height=360,
        width=None,
        margin=dict(l=40, r=40, t=50, b=40),
    )

    plot_div = plot(fig, output_type="div", include_plotlyjs=True)

    # ===== POPULARITY TREND CHART =====
    years = list(course["popularity_trend"].keys())
    trend_scores = list(course["popularity_trend"].values())

    trend_fig = go.Figure(
        data=[go.Scatter(x=years, y=trend_scores, mode="lines+markers")]
    )

    trend_fig.update_layout(
        title="Course Popularity Trend (2021–2024)",
        xaxis_title="Year",
        yaxis_title="Popularity Index",
        height=340,
        width=None,
        margin=dict(l=40, r=40, t=50, b=40),
    )

    trend_plot = plot(trend_fig, output_type="div", include_plotlyjs=True)

    return render_template(
        "course.html",
        course=course,
        course_id=course_id,
        plot_div=plot_div,
        trend_plot=trend_plot
    )


# ---------------- SAVE FAVORITES ----------------
@app.route("/favorite/<course_id>", methods=["POST"])
def favorite(course_id):
    if "user_id" not in session:
        flash("Please login to save courses ⭐")
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "SELECT id FROM favorites WHERE user_id=? AND course_id=?",
        (session["user_id"], course_id)
    )

    exists = cur.fetchone()

    if not exists:
        cur.execute(
            "INSERT INTO favorites (user_id, course_id) VALUES (?, ?)",
            (session["user_id"], course_id)
        )
        conn.commit()
        flash("Course saved to favorites ⭐")
    else:
        flash("This course is already in your favorites")

    conn.close()

    return redirect(f"/course/{course_id}")


# ---------------- VIEW FAVORITES PAGE ----------------
@app.route("/favorites")
def favorites():
    if "user_id" not in session:
        flash("Please login to view your favorite courses ⭐")
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT course_id FROM favorites 
        WHERE user_id = ?
    """, (session["user_id"],))

    saved = cur.fetchall()
    conn.close()

    favorite_ids = [row[0] for row in saved]

    fav_courses = {
        cid: COURSES[cid]
        for cid in favorite_ids if cid in COURSES
    }

    return render_template("favorites.html", favorites=fav_courses)


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT id, name, password FROM users WHERE email = ?", (email,))
        user = cur.fetchone()
        conn.close()

        if user and bcrypt.check_password_hash(user[2], password):
            session["user_id"] = user[0]
            session["user_name"] = user[1]
            flash("Login successful 🎉")
            return redirect("/")

        flash("Invalid email or password")

    return render_template("login.html")


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = bcrypt.generate_password_hash(request.form["password"])

        conn = get_db()
        cur = conn.cursor()

        try:
            cur.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, password)
            )
            conn.commit()
            flash("Account created — please login")
            return redirect("/login")

        except:
            flash("Email already exists")

        conn.close()

    return render_template("register.html")


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully")
    return redirect("/")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run()



