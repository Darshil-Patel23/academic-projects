# Online Quiz Portal

![Django](https://img.shields.io/badge/Django-092E20?logo=django) ![theme](https://img.shields.io/badge/theme-Midnight%20Glass-8b5cf6)

A full quiz platform built with Django: user registration and login, category-wise quiz browsing with search and difficulty filters, timed quiz taking with a question navigator, automatic scoring with per-answer review and explanations, a global leaderboard, and per-user profiles with attempt history. A `seed_quiz` management command loads sample quizzes.

**Theme — Midnight Glass:** deep-navy glassmorphism with frosted panels, an electric violet→cyan gradient accent, Sora/Outfit typography, and a conic-gradient score ring on the results page.

## Run it

```bash
pip install django
python manage.py migrate
python manage.py seed_quiz        # optional sample data
python manage.py createsuperuser  # to add quizzes via /admin
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Structure

- `quiz/` — app: models (Quiz, Question, Choice, Attempt), views, urls, `seed_quiz` command
- `quiz/templates/quiz/` — 10 templates (home, list, detail, take, result, leaderboard, profile, auth)
- `quiz/static/quiz/css/style.css` — the full Midnight Glass stylesheet
