"""Bloome E-commerce API - FastAPI Application."""

import json
import os

import stripe
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session

from config import (
    API_TITLE,
    API_VERSION,
    API_DESCRIPTION,
    FRONTEND_URL,
    FRONTEND_SUCCESS_URL,
    FRONTEND_CANCEL_URL,
    STRIPE_SECRET_KEY,
    STRIPE_CURRENCY,
)
from database import get_db, Product

app = FastAPI(
    title=API_TITLE,
    version=API_VERSION,
    description=API_DESCRIPTION
)

if STRIPE_SECRET_KEY:
    stripe.api_key = STRIPE_SECRET_KEY


class CartItemRequest(BaseModel):
    """Single cart item submitted to checkout."""

    id: int
    name: str
    price: float = Field(gt=0)
    quantity: int = Field(gt=0)


class CheckoutRequest(BaseModel):
    """Checkout request payload."""

    items: list[CartItemRequest]
    customer_email: EmailStr | None = None
    customer_name: str | None = None
    success_url: str | None = None
    cancel_url: str | None = None


class CheckoutSessionResponse(BaseModel):
    """Stripe checkout session response."""

    checkout_url: str
    session_id: str


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files (HTML/CSS/JS)
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")


# ============= API Routes =============

@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok", "service": "Bloome E-commerce"}


@app.get("/api/public-config")
async def public_config():
    """Public config for separately hosted frontend clients."""
    return {
        "frontend_url": FRONTEND_URL,
        "api_base_url": "/api",
        "currency": STRIPE_CURRENCY,
        "checkout_success_url": FRONTEND_SUCCESS_URL,
        "checkout_cancel_url": FRONTEND_CANCEL_URL,
    }


@app.get("/api/products")
async def get_products(category: str = None, skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """Get all products."""
    query = db.query(Product)
    if category:
        query = query.filter(Product.category == category)
    
    total = query.count()
    products = query.offset(skip).limit(limit).all()
    
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "items": [
            {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "category": p.category,
                "price_egp": p.price_egp,
                "image_url": p.image_url,
                "stock": p.stock,
                "featured": p.featured,
            }
            for p in products
        ]
    }


@app.get("/api/products/{product_id}")
async def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get a specific product."""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    return {
        "id": product.id,
        "name": product.name,
        "description": product.description,
        "category": product.category,
        "price_egp": product.price_egp,
        "image_url": product.image_url,
        "stock": product.stock,
        "featured": product.featured,
    }


@app.get("/api/featured-products")
async def get_featured_products(limit: int = 4, db: Session = Depends(get_db)):
    """Get featured products."""
    products = db.query(Product).filter(Product.featured == True).limit(limit).all()
    
    return {
        "items": [
            {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "category": p.category,
                "price_egp": p.price_egp,
                "image_url": p.image_url,
            }
            for p in products
        ]
    }


@app.get("/api/categories")
async def get_categories():
    """Get all product categories."""
    return {
        "categories": [
            {"name": "Perfume", "icon": "💐", "id": "perfume"},
            {"name": "Skin Care", "icon": "✨", "id": "skincare"},
            {"name": "Bundles", "icon": "🎁", "id": "bundles"},
        ]
    }


@app.post("/api/checkout/session", response_model=CheckoutSessionResponse)
async def create_checkout_session(payload: CheckoutRequest, request: Request):
    """Create a Stripe Checkout session for the submitted cart."""
    if not STRIPE_SECRET_KEY:
        raise HTTPException(
            status_code=503,
            detail="Stripe is not configured. Set STRIPE_SECRET_KEY to enable payments.",
        )

    if not payload.items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    line_items = []
    for item in payload.items:
        line_items.append(
            {
                "quantity": item.quantity,
                "price_data": {
                    "currency": STRIPE_CURRENCY,
                    "unit_amount": int(round(item.price * 100)),
                    "product_data": {
                        "name": item.name,
                        "metadata": {"product_id": str(item.id)},
                    },
                },
            }
        )

    success_url = payload.success_url or str(request.url_for("checkout_success"))
    cancel_url = payload.cancel_url or str(request.url_for("checkout_cancel"))

    session = stripe.checkout.Session.create(
        mode="payment",
        customer_email=payload.customer_email,
        line_items=line_items,
        success_url=success_url,
        cancel_url=cancel_url,
        metadata={
            "customer_name": payload.customer_name or "",
            "source": "bloome-ecommerce",
            "cart_items": json.dumps([item.model_dump() for item in payload.items]),
        },
    )

    return CheckoutSessionResponse(checkout_url=session.url, session_id=session.id)


@app.get("/checkout/success", response_class=HTMLResponse)
async def checkout_success():
    """Success page shown after Stripe checkout."""
    return """
    <html>
        <head><title>Bloome Payment Successful</title></head>
        <body style="font-family: Arial, sans-serif; padding: 40px; background: #111; color: #fff;">
            <h1>Payment successful</h1>
            <p>Your Bloome order was placed successfully.</p>
            <p>You can close this tab and return to the storefront.</p>
        </body>
    </html>
    """


@app.get("/checkout/cancel", response_class=HTMLResponse)
async def checkout_cancel():
    """Cancel page shown when checkout is abandoned."""
    return """
    <html>
        <head><title>Bloome Payment Cancelled</title></head>
        <body style="font-family: Arial, sans-serif; padding: 40px; background: #111; color: #fff;">
            <h1>Payment cancelled</h1>
            <p>No charges were made. You can go back and try again.</p>
        </body>
    </html>
    """


# ============= Root Routes =============

@app.get("/")
async def root():
    """Serve index.html."""
    if os.path.exists("static/index.html"):
        return FileResponse("static/index.html")
    return {"message": "Bloome E-commerce API is running!", "version": API_VERSION}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
