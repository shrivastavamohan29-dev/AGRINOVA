from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from models.institution import Institution
# ============================================================
# MODELS
# ============================================================

from models.user import User
from models.farmer import FarmerProfile

from models.category import Category
from models.product import Product
from models.inventory import Inventory
from models.product_listing import ProductListing
from models.cart import Cart


# ============================================================
# ROUTERS
# ============================================================
from routers.institutions import router as institutions_router
from routers.auth import router as auth_router
from routers.users import router as users_router
from routers.farmers import router as farmers_router
from routers.mandi import router as mandi_router
from routers.categories import router as categories_router
from routers.products import router as products_router
from routers.inventory import router as inventory_router
from routers.marketplace import router as marketplace_router
from routers.cart import router as cart_router
from routers.ai import router as ai_router


# ============================================================
# CREATE DATABASE TABLES
# ============================================================

Base.metadata.create_all(bind=engine)


# ============================================================
# FASTAPI APP
# ============================================================

app = FastAPI(
    title="AgriNexa API",
    description="AI-powered agriculture ecosystem backend",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# REGISTER ROUTERS
# ============================================================

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(farmers_router)
app.include_router(mandi_router)
app.include_router(categories_router)
app.include_router(products_router)
app.include_router(inventory_router)

app.include_router(marketplace_router)
app.include_router(cart_router)
app.include_router(institutions_router)
app.include_router(ai_router)


# ============================================================
# ROOT ENDPOINT
# ============================================================

@app.get("/")
def home():
    return {
        "message": "Welcome to AgriNexa API 🌱",
        "status": "Backend is running",
        "version": "1.0.0",
    }


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AgriNexa Backend",
    }