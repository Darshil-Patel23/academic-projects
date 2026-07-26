# Personal Blog Platform

![Django](https://img.shields.io/badge/Django-092E20?logo=django) ![theme](https://img.shields.io/badge/theme-Paper%20%26%20Ink-c2410c)

A Django blog project demonstrating URL routing (int/slug/str converters), function views, template inheritance, template filters, custom context processors, and custom middleware. Routes include home, post list (with "new post" highlighting), about (showcasing filters like `upper` and `date`), plus demo endpoints.

**Theme — Paper & Ink:** a light editorial look — cream paper background, Fraunces serif display type over Inter, hairline rules, and a terracotta accent.

## Run it

```bash
pip install django
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/home

## Structure

- `blog/` — views, context processor, middleware
- `templates/` — base + home, post list, about
- `static/css/blog.css` — the Paper & Ink stylesheet
