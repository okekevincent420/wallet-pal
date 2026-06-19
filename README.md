# WalletPal — Personal Expense Tracker

A full-stack web application for tracking personal expenses, built with Django. 
Users can log spending, organise it by category, and compare their habits against 
the average spend of other users.

---

## Problem Statement

Keeping track of personal spending across multiple categories is tedious without 
a dedicated tool. WalletPal provides a simple, private interface for logging 
expenses, managing categories, and viewing a personalised summary — with 
anonymous peer comparison built in.

---

## Features

- User registration and authentication
- Add, edit, and delete expenses
- Assign expenses to one or multiple categories (or create new ones on the fly)
- Expense summary dashboard — total spend, breakdown by category, top categories
- Peer comparison — view your average spend vs. other users anonymously
- Mobile responsive design

---

## Tech Stack

- **Backend** — Python, Django
- **Frontend** — HTML, CSS, JavaScript
- **Database** — SQLite (via Django ORM)
- **Auth** — Django AbstractUser

---

## How It Works

1. Register or log in
2. Add expenses with an amount, description, and category
3. View your expense list — edit or delete any entry
4. Visit the summary page for a breakdown by category and peer comparison

---

## Project Structure

| Component | Description |
|-----------|-------------|
| `models.py` | User, Category, and Expense models with many-to-many category relationships |
| `views.py` | Auth views (login/register/logout) + full CRUD for expenses |
| `forms.py` | Django ModelForm with custom validation and dynamic category creation |
| `urls.py` | RESTful URL patterns for all app routes |
| `templates/` | 8 HTML templates extending a shared layout |
| `static/` | CSS styling + JS confirmation dialogs |

---

## How to Run

**Prerequisites:** Python and Django must be installed.
- [Install Python](https://www.python.org/downloads/)
- [Install Django](https://docs.djangoproject.com/en/5.0/topics/install/)

```bash
git clone <your-repo-url>
cd walletpal
python manage.py migrate
python manage.py runserver
```

Then open `http://127.0.0.1:8000` in your browser.

---

## Demo

[Watch a walkthrough on YouTube](https://www.youtube.com/watch?v=n_xtYd6KX8s)

---

## What I'd Improve Next

- Add data visualisations (spending trends over time)
- Export expenses to CSV
- Switch to PostgreSQL for production readiness
- Add budget limits with alerts per category

---
