import os
import sys

from psycopg_pool import ConnectionPool

DATABASE_URL = os.environ.get("DATABASE_URL")
if not DATABASE_URL:
    sys.exit("DATABASE_URL is not set. On Dmaap, attach a Postgres database to this service.")

# Dmaap sets DATABASE_URL when a database is attached to the service.
pool = ConnectionPool(DATABASE_URL, min_size=1, max_size=5, open=False)
