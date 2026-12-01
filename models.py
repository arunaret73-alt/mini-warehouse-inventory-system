from sqlalchemy import Boolean, Column, Integer, String, Numeric, ForeignKey, UniqueConstraint, CheckConstraint, DateTime
from database import Base


class warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), unique=True, nullable=False)
    location = Column(Integer, nullable=True)

class product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    sku = Column(String(50), unique=True, nullable=False)
    selling_price = Column(Numeric(10, 2), nullable=False)

class warehouse_stock(Base):
    __tablename__ = "warehouse_stocks"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), unique=True, nullable=False)
    quantity = Column(Integer, nullable=False, default=0)
    __table_args__ = (
        UniqueConstraint("warehouse_id", "product_id"),
        CheckConstraint("quantity >= 0")
    )

class stock_log(Base):
    __tablename__ = "stock_logs"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    change_amount = Column(Integer, nullable=False)
    type = Column(String(10), nullable=False)
    unit_cost = Column(Numeric(10, 2), nullable=True)
    note = Column(String(255), nullable=True)
    created_at = Column(DateTime, nullable=False)