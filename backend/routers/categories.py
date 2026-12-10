from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.category import Category
from schemas.category import CategoryCreate, CategoryResponse
from utils.dependencies import get_current_user
from models.user import User

router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)

INITIAL_CATEGORIES = [
    {"name": "Farm Produce", "description": "Grains, pulses, vegetables, fruits, and oilseeds direct from farms"},
    {"name": "Seeds & Seedlings", "description": "High-yield seeds, organic seeds, and hybrid seedlings"},
    {"name": "Fertilizers & Nutrients", "description": "Bio-fertilizers, organic compost, chemical fertilizers"},
    {"name": "Crop Protection & Pesticides", "description": "Organic pesticides, bio-fungicides, plant protection"},
    {"name": "Farm Machinery & Equipment", "description": "Tractors, tillers, harvesters, irrigation equipment"},
    {"name": "Livestock & Animal Care", "description": "Cattle feed, veterinary care, poultry, and dairy inputs"},
    {"name": "Agri Services & Machinery Rental", "description": "Soil testing, tractor hire, drone spraying services"},
    {"name": "Farm Waste & Biomass", "description": "Crop residue, stubble, agricultural waste for rescue & reuse"},
]


@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(
    data: CategoryCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role not in ["admin", "superadmin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can create categories",
        )

    existing = db.query(Category).filter(Category.name == data.name).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category already exists",
        )

    category = Category(
        name=data.name,
        description=data.description,
    )
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


@router.post("/seed", response_model=list[CategoryResponse])
def seed_categories(
    db: Session = Depends(get_db),
):
    """Seed standard categories if not already present."""
    seeded = []
    for cat_data in INITIAL_CATEGORIES:
        cat = db.query(Category).filter(Category.name == cat_data["name"]).first()
        if not cat:
            cat = Category(name=cat_data["name"], description=cat_data["description"])
            db.add(cat)
            db.commit()
            db.refresh(cat)
        seeded.append(cat)
    return seeded


@router.get("/", response_model=list[CategoryResponse])
def get_categories(
    db: Session = Depends(get_db),
):
    categories = db.query(Category).filter(Category.is_active == True).all()
    if not categories:
        # Auto-seed on empty query
        for cat_data in INITIAL_CATEGORIES:
            cat = Category(name=cat_data["name"], description=cat_data["description"])
            db.add(cat)
        db.commit()
        categories = db.query(Category).filter(Category.is_active == True).all()
    return categories


@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(
    category_id: int,
    db: Session = Depends(get_db),
):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )
    return category