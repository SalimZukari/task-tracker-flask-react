# Task Tracker (Flask + React)

A small full-stack task list. A Flask REST API stores the tasks in a CSV file, and a React frontend lets
you add tasks, mark them as done and delete them.

**Tech:** Python, Flask, Flask-CORS, React, JavaScript (Create React App)

## Features

- Add a task (empty tasks are rejected by the API)
- Mark a task as done (shown with a line through it)
- Delete a task
- Tasks are saved in `backend/tasks.csv`, so they survive a restart

## API

| Method | Route | What it does |
|---|---|---|
| GET | `/api/tasks` | List all tasks as `{ "task": "...", "status": true/false }` |
| POST | `/api/tasks` | Add a task (`{ "task": "..." }`) |
| PUT | `/api/tasks/<index>` | Mark the task at that position as done |
| DELETE | `/api/tasks/<index>` | Delete the task at that position |

## How it's built

The API (`backend/app.py`) reads and writes a CSV file with a `task` and a `status` column and creates it
on the first run. Tasks are addressed by their position in the file. The frontend (`frontend/src/App.js`
and `Task.js`) fetches the list on load and fetches it again after every change, so the page always shows
what is stored on the server.

## How to run

You need Python 3 and Node.js.

```bash
# Terminal 1: the API on http://localhost:5000
cd backend
pip install -r requirements.txt
python app.py

# Terminal 2: the frontend on http://localhost:3000
cd frontend
npm install
npm start
```

## Possible improvements

- Give every task a stable id instead of using its position in the file
- Use SQLite instead of a CSV file
- Let a task be marked as not done again
