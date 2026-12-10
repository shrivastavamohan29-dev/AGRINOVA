from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.inventory import Inventory
from models.product import Product
from models.user import User

from schemas.inventory import (
    InventoryCreate,
    InventoryUpdate,
    InventoryResponse,
)

from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"],
)


@router.post("/", response_model=InventoryResponse, status_code=status.HTTP_201_CREATED)
def create_inventory(
    data: InventoryCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    product = (
        db.query(Product)
        .filter(Product.id == data.product_id)
        .first()
    )

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    if product.seller_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not own this product",
        )

    existing = (
        db.query(Inventory)
        .filter(Inventory.product_id == data.product_id)
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inventory already exists for this product",
        )

    inventory = Inventory(
        product_id=data.product_id,
        quantity=data.quantity,
        minimum_stock=data.minimum_stock,
    )

    db.add(inventory)
    db.commit()
    db.refresh(inventory)

    return inventory


@router.get("/my", response_model=list[InventoryResponse])
def get_my_inventory(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    user_products = db.query(Product.id).filter(Product.seller_id == current_user.id).subquery()
    inventories = db.query(Inventory).filter(Inventory.product_id.in_(user_products)).all()
    return inventories


@router.get("/{product_id}", response_model=InventoryResponse)
def get_inventory(
    product_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    inventory = (
        db.query(Inventory)
        .filter(Inventory.product_id == product_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inventory not found",
        )

    return inventory


@router.put("/{product_id}", response_model=InventoryResponse)
def update_inventory(
    product_id: int,
    data: InventoryUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    inventory = (
        db.query(Inventory)
        .filter(Inventory.product_id == product_id)
        .first()
    )

    if not inventory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inventory not found",
        )

    product = (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )

    if product.seller_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not own this product",
        )

    if data.quantity is not None:
        inventory.quantity = data.quantity

    if data.minimum_stock is not None:
        inventory.minimum_stock = data.minimum_stock

    db.commit()
    db.refresh(inventory)

    return inventory