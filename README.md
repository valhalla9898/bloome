# 🌸 Bloome E-commerce Platform

Premium perfume and skincare e-commerce website built with **FastAPI** (Python) + **HTML/CSS/JS**.

The frontend and backend are intentionally split so you can host them as separate external services while connecting them internally through API configuration.

## 🚀 Features

✅ **Product Catalog** - Browse perfumes, skincare, and bundles  
✅ **Guest Browsing** - No login required to view products  
✅ **User Authentication** - Sign up and login for purchases  
✅ **Shopping Cart** - Add/remove items, persistent storage  
✅ **Responsive Design** - Works on desktop, tablet, mobile  
✅ **SQLite Database** - Easy deployment, no external DB  
✅ **REST API** - Full API for products, users, orders  
✅ **Payment Ready** - Stripe integration placeholder  

## 📋 Requirements

- Python 3.9+
- pip (Python package manager)

## ⚙️ Installation

```bash
# Navigate to project directory
cd bloome-ecommerce

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 🏃 Running the Application

```bash
# Activate virtual environment first (if not already)
venv\Scripts\activate

# Run the server
python main.py
```

The application will start at: **http://localhost:8000**

## 📁 Project Structure

```
bloome-ecommerce/
├── main.py              # FastAPI application
├── config.py            # Configuration settings
├── database.py          # SQLite models and setup
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables
├── static/
│   ├── index.html       # Main page
│   ├── css/
│   │   └── style.css    # Styling
│   └── js/
│       └── app.js       # Frontend logic
└── bloome.db            # SQLite database (auto-created)
```

## 🔌 API Endpoints

### Products
- `GET /api/products` - Get all products
- `GET /api/products/{id}` - Get specific product
- `GET /api/featured-products` - Get featured items
- `GET /api/categories` - Get product categories

### Health
- `GET /api/health` - API status check

## 🎨 User Experience

### Guest Users
- ✅ View all products
- ✅ Browse by category
- ✅ Add items to cart
- ❌ Checkout (requires login)

### Registered Users
- ✅ All guest features
- ✅ Create account
- ✅ View order history
- ✅ Checkout and payment

## 💳 Payment Integration

Checkout now creates a Stripe Checkout Session when `STRIPE_SECRET_KEY` is configured. To enable real payments:

1. Get Stripe API keys from [stripe.com](https://stripe.com)
2. Add keys to `.env` file
3. Install Stripe: `pip install stripe`
4. Keep `STRIPE_CURRENCY`, `FRONTEND_SUCCESS_URL`, and `FRONTEND_CANCEL_URL` aligned with your deployment

### Separate Deployment Model

- Backend: FastAPI API service
- Frontend: static website or separate frontend app
- Integration: configure `window.BLOOME_CONFIG.apiBaseUrl` to point to the backend API

## 🗄️ Database

SQLite database automatically created on first run.

**Tables:**
- `products` - Product catalog
- `users` - Customer accounts
- `orders` - Purchase orders
- `cart_items` - Shopping carts

## 🔒 Security Features

- Password hashing with bcrypt
- CSRF protection ready
- CORS configured
- SQLite for safe data storage
- JWT authentication ready

## 📱 Responsive Design

The website is fully responsive:
- **Desktop** - Full grid layout
- **Tablet** - Adjusted grid (2-3 columns)
- **Mobile** - Single column, optimized

## 🚀 Deployment

### Local Testing
```bash
python main.py
# Open http://localhost:8000
```

### Azure Deployment
1. Deploy the backend as one Azure App Service
2. Deploy the frontend as a separate Azure Static Web App or App Service
3. Set `API_BASE_URL`, `FRONTEND_URL`, `STRIPE_SECRET_KEY`, and `STRIPE_CURRENCY`
4. Point the frontend config at the backend API URL

### Docker Deployment
Create `Dockerfile`:
```dockerfile
FROM python:3.11
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
```

## 📞 Support

**Email:** info@bloome.com  
**Phone:** +20 1000 000 000

## 📜 License

© 2026 Bloome Beauty. All rights reserved.

---

**Built with ❤️ for beauty lovers**
