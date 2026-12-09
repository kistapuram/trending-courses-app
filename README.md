# Trending Courses Explorer

![python](https://img.shields.io/badge/python-3.11-3776AB?style=flat-square&logo=python&logoColor=white) ![flask](https://img.shields.io/badge/flask-web app-000000?style=flat-square&logo=flask&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-database-003B57?style=flat-square&logo=sqlite&logoColor=white) ![Plotly](https://img.shields.io/badge/Plotly-charts-3F4F75?style=flat-square&logo=plotly&logoColor=white)

A Flask web app for exploring six in-demand technology courses (Data Science, Machine Learning, Artificial Intelligence, Generative AI, Data Analytics and Cybersecurity). For each course it shows the difficulty, a learning roadmap, learning outcomes, tools, career roles and a chart, and signed-in users can save favourites.

<p align="center"><img src="docs/screenshots/01-home.png" alt="Course list with search and filters" width="780"></p>

## Features

- **Search and filters** by keyword, category and level.
- **Course pages** with an estimated duration, roadmap, learning outcomes, tools and technologies, and career roles.
- **Charts** built with Plotly on the course pages.
- **Accounts and favourites.** Registration and login with bcrypt-hashed passwords; signed-in users can save courses and list them later.
- **SQLite** for users and favourites, and a `Procfile` for running under gunicorn.

<p align="center"><img src="docs/screenshots/02-course.png" alt="A course page" width="780"></p>

## Run it locally

```bash
git clone https://github.com/kistapuram/trending-courses-app.git
cd trending-courses-app
python -m venv .venv
.venv\Scripts\activate            # macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt
python init_db.py                  # creates database.db
python app.py
```

Open <http://127.0.0.1:5000>. The course content lives in [`data/courses.json`](data/courses.json), so adding a course means adding an entry there.

## Project layout

| Path | What it holds |
|---|---|
| `app.py` | Routes: course list, course details, favourites, login, register |
| `init_db.py` | Creates the users and favourites tables |
| `data/courses.json` | The course catalogue |
| `templates/`, `static/` | Pages, styles and chart images |

## Good to know

Set a private value for the Flask `secret_key` in `app.py` before deploying anywhere public.
