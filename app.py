from flask import Flask, render_template, session, redirect, url_for, request
from database.db import init_db, seed_db

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # In production, use a secure random key


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # For the purpose of this step, we hardcode the user
        session['user_id'] = 1
        session['user_name'] = 'John Doe'
        return redirect(url_for('profile'))
    return render_template("login.html")


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('landing'))


@app.route("/profile")
def profile():
    if not session.get('user_id'):
        return redirect(url_for('login'))
    # For the purpose of this step, we set the session user data (since we don't have login yet)
    # In a real app, this would be set during login.
    session['user_id'] = 1
    session['user_name'] = 'John Doe'

    # Hardcoded data
    user = {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'member_since': 'January 2023'
    }
    stats = [
        {'label': 'Total Expenses', 'value': '₹0.00'},
        {'label': 'This Month', 'value': '₹0.00'},
        {'label': 'Categories', 'value': '0'}
    ]
    recent_expenses = [
        {'category': 'Food', 'date': 'Today', 'amount': '₹250.00'},
        {'category': 'Transport', 'date': 'Yesterday', 'amount': '₹120.00'},
        {'category': 'Entertainment', 'date': '2 days ago', 'amount': '₹500.00'}
    ]
    categories = [
        {'name': 'Food', 'total': '₹250.00'},
        {'name': 'Transport', 'total': '₹120.00'},
        {'name': 'Entertainment', 'total': '₹500.00'}
    ]
    return render_template("profile.html", user=user, stats=stats, recent_expenses=recent_expenses, categories=categories)


@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return f"Edit expense {id} — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return f"Delete expense {id} — coming in Step 9"


# Initialize and seed the database on startup
with app.app_context():
    init_db()
    seed_db()


if __name__ == "__main__":
    app.run(debug=True, port=5001)