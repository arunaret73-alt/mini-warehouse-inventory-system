from fastapi import FastAPI, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from database import engine, Base, get_db
from models import warehouse
from schema import WarehouseResponse, WarehouseBase, WarehouseCreate

app = FastAPI(title="Mini Library API (FastAPI + SQLITE)")


@app.get("/warehouses", response_model=list[WarehouseResponse])
def get_books(
    search: str | None = None,
    code: str | None = None,
    location: str | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(warehouse)

    if search is not None:
        query = query.filter(
            or_(
                warehouse.name.ilike(f"%{search}%"),
                warehouse.code.ilike(f"%{search}%"),
                warehouse.location.ilike(f"%{search}%")
            )
        )
    #if year is not None:
    #    query = query.filter(Book.year >= year)
    #if available is not None:
    #    query = query.filter(Book.available == available)

    return query.all()