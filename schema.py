from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from datetime import datetime

# Warehouse
class WarehouseBase(BaseModel):
    name: str
    code: str
    location: str | None = None

class WarehouseCreate(WarehouseBase):
    pass

class WarehouseResponse(WarehouseBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

# Product
class ProductBase(BaseModel):
    name: str
    sku: str
    selling_price: Decimal

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

# Warehouse_Stock
class Warehouse_stockBase(BaseModel):
    warehouse_id: int
    product_id: int
    quantity: int

class Warehouse_stockCreate(Warehouse_stockBase):
    pass

class Warehouse_stockResponse(Warehouse_stockBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

# Stock_log
class Stock_logBase(BaseModel):
    warehouse_id: int
    product_id: int
    change_amount: int
    type: str
    unite_cost: Decimal | None = None
    note: str | None = None
    create_at: datetime

class Stock_logCreate(Stock_logBase):
    pass

class Stock_logResponse(Stock_logBase):
    id: int

    model_config = ConfigDict(from_attributes=True)