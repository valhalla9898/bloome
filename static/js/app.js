// Bloome E-commerce Frontend JS

const runtimeConfig = window.BLOOME_CONFIG || {};
const API_BASE = runtimeConfig.apiBaseUrl || '/api';
const CHECKOUT_SUCCESS_URL = runtimeConfig.checkoutSuccessUrl || `${window.location.origin}/checkout/success`;
const CHECKOUT_CANCEL_URL = runtimeConfig.checkoutCancelUrl || `${window.location.origin}/checkout/cancel`;
let cart = [];
let currentUser = null;

// Initialize on page load
document.addEventListener('DOMContentLoaded', async () => {
    console.log('Bloome E-commerce loading...');
    
    // Load featured products
    await loadFeaturedProducts();
    
    // Load categories
    await loadCategories();
    
    // Load all products
    await loadProducts();
    
    // Load cart from localStorage
    loadCartFromStorage();
    
    // Check if user is logged in
    checkAuth();
});

// Load Featured Products
async function loadFeaturedProducts() {
    try {
        const response = await fetch(`${API_BASE}/featured-products`);
        const data = await response.json();
        
        const container = document.getElementById('featured-products');
        container.innerHTML = '';
        
        data.items.forEach(product => {
            container.innerHTML += createProductCard(product);
        });
    } catch (error) {
        console.error('Error loading featured products:', error);
    }
}

// Load Categories
async function loadCategories() {
    try {
        const response = await fetch(`${API_BASE}/categories`);
        const data = await response.json();
        
        const container = document.getElementById('categories');
        container.innerHTML = '';
        
        data.categories.forEach(cat => {
            container.innerHTML += `
                <div class="category-item" onclick="filterByCategory('${cat.id}')">
                    <div class="category-icon">${cat.icon}</div>
                    <h3>${cat.name}</h3>
                </div>
            `;
        });
    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

// Load All Products
async function loadProducts() {
    try {
        const response = await fetch(`${API_BASE}/products`);
        const data = await response.json();
        
        const container = document.getElementById('products-list');
        container.innerHTML = '';
        
        data.items.forEach(product => {
            container.innerHTML += createProductCard(product);
        });
    } catch (error) {
        console.error('Error loading products:', error);
    }
}

// Filter Products
async function filterProducts() {
    const category = document.getElementById('category-filter').value;
    const url = category 
        ? `${API_BASE}/products?category=${encodeURIComponent(category)}`
        : `${API_BASE}/products`;
    
    try {
        const response = await fetch(url);
        const data = await response.json();
        
        const container = document.getElementById('products-list');
        container.innerHTML = '';
        
        if (data.items.length === 0) {
            container.innerHTML = '<p>No products found</p>';
            return;
        }
        
        data.items.forEach(product => {
            container.innerHTML += createProductCard(product);
        });
    } catch (error) {
        console.error('Error filtering products:', error);
    }
}

// Filter by Category
async function filterByCategory(categoryId) {
    const categoryMap = {
        'perfume': 'Perfume',
        'skincare': 'Skin Care',
        'bundles': 'Bundles'
    };
    
    const categoryName = categoryMap[categoryId];
    
    try {
        const response = await fetch(`${API_BASE}/products?category=${encodeURIComponent(categoryName)}`);
        const data = await response.json();
        
        const container = document.getElementById('products-list');
        container.innerHTML = '';
        
        data.items.forEach(product => {
            container.innerHTML += createProductCard(product);
        });
        
        // Scroll to products
        document.getElementById('products').scrollIntoView({ behavior: 'smooth' });
    } catch (error) {
        console.error('Error filtering by category:', error);
    }
}

// Create Product Card HTML
function createProductCard(product) {
    return `
        <div class="product-card">
            <div class="product-image">
                ${getProductEmoji(product.category)}
            </div>
            <div class="product-info">
                <div class="product-category">${product.category}</div>
                <h3 class="product-name">${product.name}</h3>
                <p style="color: #666; font-size: 14px; margin-bottom: 15px;">
                    ${product.description.substring(0, 100)}...
                </p>
                <div class="product-price">£${product.price_egp}</div>
                <button class="add-to-cart" onclick="addToCart(${product.id}, '${product.name}', ${product.price_egp})">
                    Add to Cart
                </button>
            </div>
        </div>
    `;
}

// Get Product Emoji
function getProductEmoji(category) {
    const emojis = {
        'Perfume': '💐',
        'Skin Care': '✨',
        'Bundles': '🎁'
    };
    return emojis[category] || '🛍️';
}

// Add to Cart
function addToCart(productId, productName, price) {
    if (!currentUser && !confirm('You need to log in or create an account to purchase. Continue?')) {
        openAuth();
        return;
    }
    
    const existingItem = cart.find(item => item.id === productId);
    
    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cart.push({
            id: productId,
            name: productName,
            price: price,
            quantity: 1
        });
    }
    
    saveCartToStorage();
    updateCartBadge();
    alert(`${productName} added to cart!`);
}

// Update Cart Badge
function updateCartBadge() {
    const badge = document.getElementById('cart-badge');
    const total = cart.reduce((sum, item) => sum + item.quantity, 0);
    badge.textContent = total;
}

// Save Cart to Storage
function saveCartToStorage() {
    localStorage.setItem('bloome_cart', JSON.stringify(cart));
}

// Load Cart from Storage
function loadCartFromStorage() {
    const stored = localStorage.getItem('bloome_cart');
    if (stored) {
        cart = JSON.parse(stored);
        updateCartBadge();
    }
}

// Open Cart Modal
function openCart() {
    const modal = document.getElementById('cart-modal');
    const itemsContainer = document.getElementById('cart-items');
    
    if (cart.length === 0) {
        itemsContainer.innerHTML = '<p>Your cart is empty</p>';
    } else {
        let html = '';
        let total = 0;
        
        cart.forEach((item, index) => {
            const itemTotal = item.price * item.quantity;
            total += itemTotal;
            
            html += `
                <div class="cart-item">
                    <div>
                        <strong>${item.name}</strong><br>
                        Qty: <input type="number" value="${item.quantity}" onchange="updateCartQty(${index}, this.value)" style="width: 50px;">
                    </div>
                    <div>
                        <strong>£${itemTotal.toFixed(2)}</strong>
                        <button onclick="removeFromCart(${index})" style="margin-left: 10px; background: #ff4444; color: white; padding: 5px 10px; border: none; border-radius: 4px; cursor: pointer;">Remove</button>
                    </div>
                </div>
            `;
        });
        
        itemsContainer.innerHTML = html;
        document.getElementById('cart-total').textContent = total.toFixed(2);
    }
    
    modal.classList.add('show');
}

// Close Cart Modal
function closeCart() {
    document.getElementById('cart-modal').classList.remove('show');
}

// Update Cart Quantity
function updateCartQty(index, newQty) {
    const qty = parseInt(newQty);
    if (qty <= 0) {
        removeFromCart(index);
    } else {
        cart[index].quantity = qty;
        saveCartToStorage();
        updateCartBadge();
        openCart(); // Refresh modal
    }
}

// Remove from Cart
function removeFromCart(index) {
    cart.splice(index, 1);
    saveCartToStorage();
    updateCartBadge();
    openCart(); // Refresh modal
}

// Checkout
async function checkout() {
    if (!currentUser) {
        alert('Please log in to proceed with checkout');
        closeCart();
        openAuth();
        return;
    }
    
    if (cart.length === 0) {
        alert('Your cart is empty');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/checkout/session`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                items: cart,
                customer_email: currentUser.email || null,
                customer_name: currentUser.name || null,
                success_url: CHECKOUT_SUCCESS_URL,
                cancel_url: CHECKOUT_CANCEL_URL
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || 'Unable to start checkout');
        }

        window.location.href = data.checkout_url;
    } catch (error) {
        console.error('Checkout error:', error);
        alert(error.message || 'Checkout failed');
    }
}

// Open Auth Modal
function openAuth() {
    document.getElementById('auth-modal').classList.add('show');
}

// Close Auth Modal
function closeAuth() {
    document.getElementById('auth-modal').classList.remove('show');
}

// Handle Authentication
async function handleAuth(event) {
    event.preventDefault();
    
    const form = event.target;
    const email = form.querySelector('input[type="email"]').value;
    const password = form.querySelector('input[type="password"]').value;
    
    // TODO: Implement real authentication with backend
    currentUser = {
        email: email,
        name: email.split('@')[0]
    };
    
    localStorage.setItem('bloome_user', JSON.stringify(currentUser));
    alert('Welcome, ' + currentUser.name + '!');
    
    closeAuth();
    checkAuth();
}

// Check Authentication
function checkAuth() {
    const stored = localStorage.getItem('bloome_user');
    if (stored) {
        currentUser = JSON.parse(stored);
        document.getElementById('auth-btn').textContent = `Logout (${currentUser.name})`;
        document.getElementById('auth-btn').onclick = logout;
    } else {
        currentUser = null;
        document.getElementById('auth-btn').textContent = 'Login';
        document.getElementById('auth-btn').onclick = openAuth;
    }
}

// Logout
function logout() {
    localStorage.removeItem('bloome_user');
    currentUser = null;
    alert('You have been logged out');
    checkAuth();
}

// Add navigation listeners
document.addEventListener('DOMContentLoaded', () => {
    // Cart button listener
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        if (link.textContent.includes('Cart')) {
            link.onclick = (e) => {
                e.preventDefault();
                openCart();
            };
        }
    });
});
