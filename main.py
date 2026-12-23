from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI
from pydantic import BaseModel, Field

from db import pool


@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open()
    yield
    pool.close()


app = FastAPI(title="FastAPI and Postgres on Dmaap", lifespan=lifespan)


class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class Item(BaseModel):
    id: int
    name: str
    created_at: datetime


@app.get("/")
def index():
    return {"message": "FastAPI and Postgres on Dmaap", "docs": "/docs", "routes": ["GET /items", "POST /items", "GET /health"]}


@app.get("/health")
def health():
    # Dmaap sends visitors to a new version only after this answers with a status below 400.
    with pool.connection() as conn:
        conn.execute("SELECT 1")
    return {"status": "ok", "database": "ok"}


@app.get("/items", response_model=list[Item])
def list_items():
    with pool.connection() as conn:
        rows = conn.execute("SELECT id, name, created_at FROM items ORDER BY id DESC LIMIT 50").fetchall()
    return [Item(id=r[0], name=r[1], created_at=r[2]) for r in rows]


@app.post("/items", response_model=Item, status_code=201)
def create_item(item: ItemIn):
    with pool.connection() as conn:
        r = conn.execute(
            "INSERT INTO items (name) VALUES (%s) RETURNING id, name, created_at", (item.name.strip(),)
        ).fetchone()
    return Item(id=r[0], name=r[1], created_at=r[2])
