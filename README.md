# Querra - Complaint Management System

A full-stack complaint management system built using Flask and MySQL.

## 🌐 Live Demo

https://querra-complaint-management-system.onrender.com/login

## 🚀 Features

- User Registration & Login
- Admin Login
- Complaint Submission
- Complaint Tracking
- Status Updates
- Notifications
- Department & Category Management

## 🛠️ Tech Stack

- Python
- Flask
- MySQL (Aiven Cloud)
- HTML
- CSS
- JavaScript
- Render
- GitHub

## ⚙️ Setup & Environment Variables

1. Create and activate a Python virtual environment, then install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Configure the Aiven MySQL environment variables (SSL is enabled automatically by `mysql-connector-python`):

   - `DB_HOST` — Aiven MySQL host
   - `DB_PORT` — Aiven MySQL port
   - `DB_USER` — Database username
   - `DB_PASSWORD` — Database password
   - `DB_NAME` — Database name (e.g., `defaultdb`)
   - `SECRET_KEY` *(optional)* — Flask session secret key

3. Run the application locally or with Gunicorn in production:

   ```bash
   python -m backend.app
   ```

   Production start command:

   ```bash
   gunicorn backend.app:app
   ```

## 👩‍💻 Developed by

Pranati Allurkar