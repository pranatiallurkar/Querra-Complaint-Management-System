"""Database connection helper for MariaDB using the official mariadb driver."""

import os
import mariadb

# db_connect.py — Database connection helper for MariaDB
# Uses environment variables to configure the cloud/local database connection


def get_connection():
    """Return a new MariaDB connection configured from environment variables."""
    config = {
        "host": os.getenv("DB_HOST"),
        "port": int(os.getenv("DB_PORT")),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_NAME"),
        # Automatically commit single-statement queries unless managed explicitly
        "autocommit": True,
        "ssl": True
    }

    try:
        return mariadb.connect(**config)
    except mariadb.Error as e:
        # Surface a descriptive RuntimeError so Flask's error handler returns JSON
        raise RuntimeError(f"Database connection error: {e}")