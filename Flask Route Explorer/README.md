# Flask Route Explorer

![Flask](https://img.shields.io/badge/Flask-000000?logo=flask) ![theme](https://img.shields.io/badge/theme-Aurora%20Gradient-a855f7)

A compact Flask lab that demonstrates the routing toolkit: static routes, dynamic URL parameters, `url_for` redirects, and live client-side time via **Flask-Moment**. Every route renders through a shared glass-card layout.

**Theme — Aurora Gradient:** soft indigo→fuchsia radial washes, a floating frosted white card, pill navigation, and Plus Jakarta Sans.

## Routes

| Route | What it shows |
|-------|---------------|
| `/` | landing card |
| `/home`, `/about` | static routes |
| `/contact/<name>` | dynamic URL parameter |
| `/user/<name>` | conditional `redirect(url_for(...))` |
| `/time` | Flask-Moment localised current time |

## Run it

```bash
pip install flask flask-moment
python app.py
```

Open http://127.0.0.1:5000/
