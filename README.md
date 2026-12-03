# To-Do Web App

A simple to-do list web app built with **Flask**, **HTML** and **CSS**. Tasks are stored in a local JSON file, so no database setup is needed. It is a good beginner project for learning how a Python backend, HTML templates and CSS work together.

## Features

- Add, edit, complete and delete tasks
- Filter tasks by All, Active or Done
- Remaining-task counter
- Clear all completed tasks at once
- Tasks saved to `tasks.json`, so they persist between runs
- Clean, responsive layout that works on desktop and mobile

## Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** HTML (Jinja2 templates), CSS
- **Storage:** JSON file

## Project Structure

```
todo-webapp/
├── app.py              # Flask app and routes
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Page template
└── static/
    └── style.css       # Styling
```

## Getting Started

### Prerequisites

- Python 3.8 or newer
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR-USERNAME/todo-webapp.git
cd todo-webapp

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## How It Works

| Route                | Method | Purpose                      |
|----------------------|--------|------------------------------|
| `/`                  | GET    | Show tasks (supports `?filter=all/active/done`) |
| `/add`               | POST   | Add a new task               |
| `/toggle/<id>`       | POST   | Mark a task done or not done |
| `/edit/<id>`         | POST   | Rename a task                |
| `/delete/<id>`       | POST   | Delete a task                |
| `/clear-completed`   | POST   | Remove all completed tasks   |

## Ideas for Improvement

- [ ] Due dates and priorities
- [ ] Switch from JSON to SQLite
- [ ] User accounts and login
- [ ] Search and sorting
- [ ] Deploy online (Render, PythonAnywhere, etc.)

## License

This project is open source and free to use for learning.
