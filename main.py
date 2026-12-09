from fastapi import FastAPI, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from database import engine, Base, get_db
from models import Warehouse, Product, Warehouse_stock, Stock_log
from schema import WarehouseResponse, WarehouseBase, WarehouseCreate

app = FastAPI(title="Mini Library API (FastAPI + SQLITE)")

@app.post("/warehouses/new", status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse: WarehouseCreate, db: Session = Depends(get_db)):
    exist = db.query(Warehouse).filter(Warehouse.code == warehouse.code).first()
    if exist:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Warehouse already exists")

    new_warehouse = Warehouse(**warehouse.model_dump())

    new_warehouse.name = warehouse.name
    new_warehouse.code = warehouse.code
    new_warehouse.location = warehouse.location

    db.add(new_warehouse)
    db.commit()
    db.refresh(new_warehouse)
    return {"message": "Warehouse created!", "warehouse": new_warehouse}

@app.get("/warehouses", response_model=list[WarehouseResponse])
def get_warehouses(
    search: str | None = None,
    code: str | None = None,
    location: str | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Warehouse)

    if search is not None:
        query = query.filter(
            or_(
                Warehouse.name.ilike(f"%{search}%"),
                Warehouse.code.ilike(f"%{search}%"),
                Warehouse.location.ilike(f"%{search}%")
            )
        )
    if code is not None:
        query = query.filter(Warehouse.code.ilike(f"%{code}%"))
    if location is not None:
        query = query.filter(Warehouse.location.ilike(f"%{location}%"))

    return query.all()

@app.get("/warehouses/{warehouse_id}/stock", response_model=list[WarehouseResponse]) #
def get_warehouse_stock_by_id(warehouse_id: int, db: Session = Depends(get_db)):
    warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(status_code=404, detail="Warehouse not found")

    warehouse_stocks = (
        db.query(
            Product.id,
            Product.name,
            Product.sku,
            Product.selling_price,
            Warehouse_stock.quantity,
        )
        .join(Warehouse_stock, Warehouse_stock.product_id == Product.id)
        .filter(Warehouse_stock.warehouse_id == warehouse_id)
        .all()
    )
    return warehouse_stocks