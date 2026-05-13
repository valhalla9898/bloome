"""Configuration settings for Bloome E-commerce."""

import os
from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parent

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./bloome.db")

# API Settings
API_TITLE = "Bloome E-commerce API"
API_VERSION = "1.0.0"
API_DESCRIPTION = "Premium perfume and skincare e-commerce platform"

# Frontend
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:8000")
FRONTEND_SUCCESS_URL = os.getenv("FRONTEND_SUCCESS_URL", f"{FRONTEND_URL}/checkout/success")
FRONTEND_CANCEL_URL = os.getenv("FRONTEND_CANCEL_URL", f"{FRONTEND_URL}/checkout/cancel")
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api")

# Stripe (Payment)
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
STRIPE_PUBLISHABLE_KEY = os.getenv("STRIPE_PUBLISHABLE_KEY", "")
STRIPE_CURRENCY = os.getenv("STRIPE_CURRENCY", "egp")

# JWT
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Company Info
COMPANY_NAME = "Bloome Beauty"
COMPANY_EMAIL = "info@bloome.com"
COMPANY_PHONE = "+20 1000 000 000"

# Currency
CURRENCY = "EGP"
CURRENCY_SYMBOL = "£"
