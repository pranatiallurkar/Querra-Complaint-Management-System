"""Database connection helper for Aiven MySQL using mysql-connector-python."""

import os
import mysql.connector
from mysql.connector import Error


def get_connection():
    """Return an SSL-enabled MySQL connection configured from environment variables."""
    required_vars = ("DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME")
    missing = [var for var in required_vars if not os.getenv(var)]
    if missing:
        raise RuntimeError(f"Missing required database environment variables: {', '.join(missing)}")

    port_raw = (os.getenv("DB_PORT") or "3306").strip()
    try:
        port = int(port_raw)
    except ValueError as e:
        raise RuntimeError(f"Invalid DB_PORT value '{port_raw}': {e}")

    config = {
        "host": os.getenv("DB_HOST"),
        "port": port,
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_NAME"),
        "autocommit": True,
        "ssl_disabled": False,
    }

    try:
        return mysql.connector.connect(**config)
    except Error as e:
        raise RuntimeError(f"Database connection error: {e}")
