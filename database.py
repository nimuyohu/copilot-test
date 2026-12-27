import os
import sqlite3


def get_connection() -> sqlite3.Connection:
    """Connect to DATABASE_PATH, or app.db if it is not set."""
    return sqlite3.connect(os.environ.get("DATABASE_PATH", "app.db"))
