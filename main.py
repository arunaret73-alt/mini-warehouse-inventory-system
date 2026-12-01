from fastapi import FastAPI, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from database import engine, Base, get_db
from models import warehouse
from schema import BookResponse, BookCreate, BookUpdate

app = FastAPI(title="Mini Library API (FastAPI + SQLITE)")

#

@app.get("/warehouses", response_model=list[BookResponse])
def get_books(
    search: str | None = None,
    year: int | None = None,
    available: bool | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Book)

    if search is not None:
        query = query.filter(
            or_(
                Book.title.ilike(f"%{search}%"),
                Book.author.ilike(f"%{search}%")
            )
        )
    if year is not None:
        query = query.filter(Book.year >= year)
    if available is not None:
        query = query.filter(Book.available == available)

    return query.all()