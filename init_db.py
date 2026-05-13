"""Initialize Bloome database with sample products."""

from database import SessionLocal, Product

def init_database():
    """Add sample products to database."""
    db = SessionLocal()
    
    # Check if products already exist
    existing = db.query(Product).count()
    if existing > 0:
        print(f"Database already has {existing} products. Skipping initialization.")
        db.close()
        return
    
    # Sample products
    products = [
        # Perfumes
        Product(
            name="Midnight Elegance",
            description="A sophisticated blend of oud, rose, and amber for evening elegance",
            category="Perfume",
            price_egp=850,
            stock=50,
            featured=True,
            image_url="/static/images/perfume1.jpg"
        ),
        Product(
            name="Spring Blossom",
            description="Fresh floral notes of jasmine and peony for daytime wear",
            category="Perfume",
            price_egp=720,
            stock=40,
            featured=True,
            image_url="/static/images/perfume2.jpg"
        ),
        Product(
            name="Ocean Breeze",
            description="Crisp aquatic fragrance with citrus top notes and musk base",
            category="Perfume",
            price_egp=680,
            stock=35,
            featured=False,
            image_url="/static/images/perfume3.jpg"
        ),
        Product(
            name="Luxe Noir",
            description="Deep, mysterious blend perfect for confident individuals",
            category="Perfume",
            price_egp=950,
            stock=25,
            featured=True,
            image_url="/static/images/perfume4.jpg"
        ),
        
        # Skincare
        Product(
            name="Hydrating Face Serum",
            description="Intensive hydration with hyaluronic acid and vitamin C",
            category="Skin Care",
            price_egp=420,
            stock=60,
            featured=False,
            image_url="/static/images/serum1.jpg"
        ),
        Product(
            name="Luxury Night Cream",
            description="Rich moisturizer with retinol and peptides for overnight renewal",
            category="Skin Care",
            price_egp=580,
            stock=45,
            featured=True,
            image_url="/static/images/cream1.jpg"
        ),
        Product(
            name="Gentle Cleansing Oil",
            description="Oil cleanser that removes makeup while nourishing skin",
            category="Skin Care",
            price_egp=350,
            stock=70,
            featured=False,
            image_url="/static/images/cleanser1.jpg"
        ),
        Product(
            name="Brightening Face Mask",
            description="Sheet mask with vitamin E and chamomile extract",
            category="Skin Care",
            price_egp=280,
            stock=80,
            featured=False,
            image_url="/static/images/mask1.jpg"
        ),
        
        # Bundles
        Product(
            name="Complete Beauty Bundle",
            description="Perfume + Night Cream + Face Serum combo - Save 15%",
            category="Bundles",
            price_egp=1480,
            stock=30,
            featured=True,
            image_url="/static/images/bundle1.jpg"
        ),
        Product(
            name="Skincare Essentials Kit",
            description="Cleanser + Serum + Mask for complete daily routine",
            category="Bundles",
            price_egp=980,
            stock=40,
            featured=False,
            image_url="/static/images/bundle2.jpg"
        ),
        Product(
            name="Fragrance Collection Gift Set",
            description="3 luxury perfumes in elegant gift packaging",
            category="Bundles",
            price_egp=2200,
            stock=15,
            featured=True,
            image_url="/static/images/bundle3.jpg"
        ),
    ]
    
    # Add products to database
    db.add_all(products)
    db.commit()
    
    print(f"✅ Initialized database with {len(products)} sample products")
    
    # List all products
    all_products = db.query(Product).all()
    print(f"📦 Total products in database: {len(all_products)}")
    for p in all_products:
        print(f"  - {p.name} (£{p.price_egp}) - {p.category}")
    
    db.close()


if __name__ == "__main__":
    init_database()
