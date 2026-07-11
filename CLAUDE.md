# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with the Expense Tracker (Spendly) repository.

## Project Overview

Expense Tracker is a Flask web application for personal expense management. It includes:
- Landing page with product information
- User authentication (registration/login - placeholder implementations)
- Privacy policy and terms of service pages
- Placeholder routes for expense management features (to be implemented by students)
- SQLite database for data persistence (to be implemented in `database/db.py`)

## Key Architectural Points

### Application Structure
- **app.py**: Main Flask application containing all route definitions
- **templates/**: HTML templates using Jinja2 inheritance (all extend `base.html`)
- **static/**: CSS (`style.css`) and JavaScript (`main.js`) assets
- **database/**: Database layer (to be implemented in `db.py`)

### Template Inheritance
All templates extend `templates/base.html` which provides:
- Consistent navigation bar (shows login/logout links based on session)
- Common footer with links to terms and privacy
- CSS and JS includes
- Blocks for `title`, `head`, `content`, and `scripts`

### Static Files
- CSS: `static/css/style.css` (contains CSS variables for theming)
- JavaScript: `static/js/main.js` (currently empty, for future interactivity)
- Images would go in `static/images/` if needed

### Database Layer (Student Implementation)
Students must implement three functions in `database/db.py`:
1. `get_db()`: Returns SQLite connection with `row_factory=sqlite3.Row` and foreign keys enabled
2. `init_db()`: Creates tables using `CREATE TABLE IF NOT EXISTS` for:
   - `users` (id, username, email, password_hash, etc.)
   - `categories` (id, name, user_id for custom categories)
   - `expenses` (id, amount, description, date, category_id, user_id)
3. `seed_db()`: Inserts sample data for development testing

### Data Flow
1. Routes in `app.py` handle HTTP requests and session management
2. Routes call template rendering functions with data (hardcoded or from database)
3. Templates use Jinja2 syntax to display data and conditionally render elements
4. Static assets are referenced via `url_for('static', filename='...')`

## Common Commands

### Setup & Execution
```bash
# Install dependencies
pip install -r requirements.txt

# Start development server (port 5001)
python app.py

# Alternative Flask CLI method
export FLASK_APP=app.py
export FLASK_ENV=development
flask run --port=5001
```

### Testing
```bash
# Run all tests (when tests are added)
pytest

# Run tests with verbose output
pytest -v
```

### Database Operations (when implemented)
```bash
# Initialize database with tables
python -c "from database.db import init_db; init_db()"

# Seed database with sample data
python -c "from database.db import seed_db; seed_db()"
```

## Important Notes for Claude Code

### When Working on Routes
- Keep route handlers in `app.py` focused on request handling and delegation
- Avoid placing complex business logic directly in route functions
- Use template inheritance: all HTML files should extend `base.html`
- Reference static files using `url_for('static', filename='css/style.css')`
- Use `url_for()` for internal links (e.g., `url_for('login')`)

### When Working on Database
- Implement parameterized queries to prevent SQL injection
- Use SQLite's `row_factory` to return dict-like rows
- Ensure foreign key constraints are enabled in `get_db()`
- The database file `expense_tracker.db` will be created in the project root (gitignored)

### When Working on Templates
- All templates must extend `base.html`
- Use Jinja2 blocks: `{% block content %}` for main content
- Access session data via `session.get('key', 'default')`
- Use conditional rendering for authenticated vs. guest users (see `base.html` nav)

### When Working on Static Assets
- CSS modifications go in `static/css/style.css`
- Utilize CSS variables defined in `:root` for theming
- JavaScript goes in `static/js/main.js`
- Clear browser cache when testing CSS/JS changes (or disable cache in dev tools)

## Project-Specific Conventions

### URL Structure
- `/` - Landing page
- `/register` - User registration (placeholder)
- `/login` - User login (placeholder)
- `/profile` - User dashboard (shows hardcoded data)
- `/logout` - Clears session
- `/terms` - Terms of service
- `/privacy` - Privacy policy
- `/expenses/add` - Placeholder for expense creation
- `/expenses/<id>/edit` - Placeholder for expense editing
- `/expenses/<id>/delete` - Placeholder for expense deletion

### Session Management
- Uses Flask's built-in session handling
- Secret key hardcoded in `app.py` (should be environment variable in production)
- Sets `user_id` and `user_name` on login (currently hardcoded to user ID 1)

### Styling Approach
- CSS uses custom properties (variables) for easy theming
- Responsive design with mobile-first breakpoints at 900px and 600px
- Consistent spacing using `rem` units
- Subtle animations and transitions for interactive elements

## Troubleshooting

### Common Issues
- **Port already in use**: Change port in `app.py` or use `flask run --port=DIFFERENT_PORT`
- **Template not found**: Ensure template extends `base.html` and filename matches exactly
- **Static files not updating**: Hard refresh browser (Cmd+Shift+R) or disable cache in dev tools
- **Database errors**: Verify `database/db.py` implementations return proper connections

### Development Tips
- Enable Flask debug mode for auto-reloading on code changes
- Check `flask.log` for runtime errors if debugging is needed
- The `.gitignore` file prevents committing `venv/`, `expense_tracker.db`, and `__pycache__/`