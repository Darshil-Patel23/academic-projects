# Student Contact Manager

![Express](https://img.shields.io/badge/Express-000000?logo=express) ![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb) ![theme](https://img.shields.io/badge/theme-Boardroom-2563eb)

A REST-backed contact manager: an Express server exposes `POST /contacts` and `GET /contacts` over MongoDB, and a vanilla-JS frontend adds contacts and renders the live table.

**Theme — Boardroom:** corporate slate-and-white with a steel-blue accent, an app bar with a logo mark, panel cards, and a dense uppercase-header data table (IBM Plex Sans).

## Run it

```bash
npm install          # express + mongodb driver
# start MongoDB locally on mongodb://localhost:27017
npm start            # runs backend/server.js on :3000
```

Open http://localhost:3000/

## Structure

- `backend/server.js` — Express app, MongoDB connection, REST endpoints, static hosting
- `frontend/` — `index.html`, `styles.css`, `script.js` (fetch-based UI)
