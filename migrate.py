"""Runs before each deploy on Dmaap (the pre-deploy command), and by hand with `python migrate.py`."""
import psycopg

from db import DATABASE_URL

with psycopg.connect(DATABASE_URL) as conn:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS items (
            id         serial PRIMARY KEY,
            name       text NOT NULL CHECK (length(name) BETWEEN 1 AND 200),
            created_at timestamptz NOT NULL DEFAULT now()
        )
        """
    )
print("migrations done")
