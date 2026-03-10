from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from werkzeug.utils import secure_filename
import re
import json
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# Sample product data (in production, use database)
PRODUCTS = {
    'perfumes': [
        {'id': 1, 'name': 'Luxury Rose Perfume', 'price': 89.99, 'image': 'perfumes/perfume1.jpg', 'desc': 'Elegant rose scent'},
        {'id': 2, 'name': 'Ocean Man', 'price': 98.99, 'image': 'perfumes/perfume2.jpg', 'desc': 'BELLAVITA'},
        {'id': 3, 'name': 'Hydra Energy', 'price': 198.32, 'image': 'perfumes/perfume3.jpg', 'desc': 'WILD STONE'},
        {'id': 4, 'name': 'Wild Play', 'price': 263.99, 'image': 'perfumes/perfume4.jpg', 'desc': 'CHOCOLATE'},
        {'id': 5, 'name': 'Eau de Parfum', 'price': 564, 'image': 'perfumes/perfume5.jpg', 'desc': 'PINK CITY'},
        {'id': 6, 'name': 'Blue Seduction', 'price': 532, 'image': 'perfumes/perfume6.jpg', 'desc': 'NISARA'},
        {'id': 7, 'name': 'Vanilla Rush', 'price': 962, 'image': 'perfumes/perfume7.jpg', 'desc': 'NISARA'},
        {'id': 8, 'name': 'ARABIAN', 'price': 532, 'image': 'perfumes/perfume8.jpg', 'desc': 'ARABIAN AROMA'},
        {'id': 9, 'name': 'OUD', 'price': 852, 'image': 'perfumes/perfume9.jpg', 'desc': 'OUD ROSES'},
        {'id': 10, 'name': 'LIQUID', 'price': 896, 'image': 'perfumes/perfume10.jpg', 'desc': 'PATUS'},
        {'id': 11, 'name': 'BLEU UE CHANEL', 'price': 321, 'image': 'perfumes/perfume11.jpg', 'desc': 'EAU DE CHANEL'},
        {'id': 12, 'name': 'FIRE', 'price': 632, 'image': 'perfumes/perfume12.jpg', 'desc': 'THE MAN COMPANY'},
        {'id': 13, 'name': 'N*5 CHANEL', 'price': 463, 'image': 'perfumes/perfume13.jpg', 'desc': 'EAU DE PARFUM'},
        {'id': 14, 'name': 'INCANDESSENCE', 'price': 936, 'image': 'perfumes/perfume14.jpg', 'desc': 'INCAN'},
        {'id': 15, 'name': 'Ocean Breze', 'price': 65.50, 'image': 'perfumes/perfume15.jpg', 'desc': 'Fresh oceanic notes'}
    ],
    'gadgets': [
        {'id': 1, 'name': 'Gaming Products', 'price': 129.99, 'image': 'gadgets/gadget1.jpg', 'desc': 'Noise-cancelling'},
        {'id': 2, 'name': 'Bunch of Gadgets', 'price': 12999.99, 'image': 'gadgets/gadget2.jpg', 'desc': 'ALL in One'},
        {'id': 3, 'name': 'Smart Watch', 'price': 5263.99, 'image': 'gadgets/gadget3.jpg', 'desc': 'Watch'},
        {'id': 4, 'name': 'Dual Work watch', 'price': 4545.00, 'image': 'gadgets/gadget4.jpg', 'desc': 'watch'},
        {'id': 5, 'name': 'Headphones (wired)', 'price': 349.99, 'image': 'gadgets/gadget5.jpg', 'desc': 'Wired Headset'},
        {'id': 6, 'name': 'Neckband', 'price': 459.99, 'image': 'gadgets/gadget6.jpg', 'desc': 'NECKBAND'},
        {'id': 7, 'name': 'EARPODS', 'price': 499.99, 'image': 'gadgets/gadget7.jpg', 'desc': 'EAR PODS'},
        {'id': 8, 'name': 'JBL SPEAKER', 'price': 6999.99, 'image': 'gadgets/gadget8.jpg', 'desc': 'SPEAKER'},
        {'id': 9, 'name': 'GAMING MOUSE', 'price': 3549.99, 'image': 'gadgets/gadget9.jpg', 'desc': 'MOUSE'},
        {'id': 10, 'name': 'WIRELESS CHARGER', 'price': 1000.99, 'image': 'gadgets/gadget10.jpg', 'desc': 'CHARGER'},
        {'id': 11, 'name': 'WIRELESS MOUSE KEYBOARD', 'price': 1499.99, 'image': 'gadgets/gadget11.jpg', 'desc': 'TWO in One'},
        {'id': 12, 'name': 'PS 5', 'price': 19999.99, 'image': 'gadgets/gadget12.jpg', 'desc': 'PS 5'},
        {'id': 13, 'name': 'PHONE STAND', 'price': 899.99, 'image': 'gadgets/gadget13.jpg', 'desc': 'Three in one'},
        {'id': 14, 'name': 'UNIX HEADSET', 'price': 1999.99, 'image': 'gadgets/gadget14.jpg', 'desc': 'HEADSET'},
        {'id': 15, 'name': 'AMAZON ALEXA', 'price': 4999.99, 'image': 'gadgets/gadget15.jpg', 'desc': 'Multi uses'}
    ],
    'watches': [
        {'id': 1, 'name': 'Classic Steel Watch', 'price': 199.99, 'image': 'watches/watch1.jpg', 'desc': 'Water resistant'},
        {'id': 2, 'name': 'Swatch', 'price': 2199.99, 'image': 'watches/watch2.jpg', 'desc': 'Water resistant'},
        {'id': 3, 'name': 'Gold watch', 'price': 3219.99, 'image': 'watches/watch3.jpg', 'desc': 'Water resistant'},
        {'id': 4, 'name': 'Silver Swatch', 'price': 2099.99, 'image': 'watches/watch4.jpg', 'desc': 'Water resistant'},
        {'id': 5, 'name': 'Braze watch', 'price': 699.99, 'image': 'watches/watch5.jpg', 'desc': 'Water resistant'},
        {'id': 6, 'name': 'Silver watch', 'price': 569.99, 'image': 'watches/watch6.jpg', 'desc': 'Water resistant'},
        {'id': 7, 'name': 'Ladies watch', 'price': 899.99, 'image': 'watches/watch7.jpg', 'desc': 'Water resistant'},
        {'id': 8, 'name': 'Blaze watch', 'price': 599.99, 'image': 'watches/watch8.jpg', 'desc': 'Water resistant'},
        {'id': 9, 'name': 'Chain Link', 'price': 6399.99, 'image': 'watches/watch9.jpg', 'desc': 'Water resistant'},
        {'id': 10, 'name': 'Baby watch', 'price': 199.99, 'image': 'watches/watch10.jpg', 'desc': 'Water resistant'},
        {'id': 11, 'name': 'Smart watch', 'price': 2199.99, 'image': 'watches/watch11.jpg', 'desc': 'Water resistant'},
        {'id': 12, 'name': 'Round watch', 'price': 3699.99, 'image': 'watches/watch12.jpg', 'desc': 'Water resistant'},
        {'id': 13, 'name': 'Silver Luxury Watch', 'price': 299.50, 'image': 'watches/watch13.jpg', 'desc': 'Automatic movement'}
    ],
    'dresses': [
        {'id': 1, 'name': 'Summer Floral Dress', 'price': 679.99, 'image': 'dresses/dress1.jpg', 'desc': 'Light cotton fabric'},
        {'id': 2, 'name': 'Chudidhar', 'price': 799.99, 'image': 'dresses/dress2.jpg', 'desc': 'Light cotton fabric'},
        {'id': 3, 'name': 'Coat Blazer', 'price': 4999.99, 'image': 'dresses/dress3.jpg', 'desc': 'cotton fabric'},
        {'id': 4, 'name': 'Casual Shirt', 'price': 599.99, 'image': 'dresses/dress4.jpg', 'desc': 'fabric'},
        {'id': 5, 'name': 'DHOTHI SET', 'price': 1799.99, 'image': 'dresses/dress5.jpg', 'desc': 'Light cotton fabric'},
        {'id': 6, 'name': 'T-Shirt', 'price': 299.99, 'image': 'dresses/dress6.jpg', 'desc': 'Silk fabric'},
        {'id': 7, 'name': 'Lycra Pant', 'price': 499.99, 'image': 'dresses/dress7.jpg', 'desc': 'cotton fabric'},
        {'id': 8, 'name': 'Grand Saree', 'price': 2999.99, 'image': 'dresses/dress8.jpg', 'desc': 'weight'},
        {'id': 9, 'name': 'Chudi set', 'price': 999.99, 'image': 'dresses/dress9.jpg', 'desc': 'Light cotton fabric'},
        {'id': 10, 'name': 'Chudi ', 'price': 789.99, 'image': 'dresses/dress10.jpg', 'desc': 'Light cotton fabric'},
        {'id': 11, 'name': 'Grand Dress', 'price': 1799.99, 'image': 'dresses/dress11.jpg', 'desc': 'Light cotton fabric'},
        {'id': 12, 'name': 'Fashion Dress', 'price': 6399.99, 'image': 'dresses/dress12.jpg', 'desc': 'Light cotton fabric'},
        {'id': 13, 'name': 'Casual Outfit', 'price': 899.99, 'image': 'dresses/dress13.jpg', 'desc': 'Light cotton fabric'},
        {'id': 14, 'name': 'Salwar', 'price': 999.99, 'image': 'dresses/dress14.jpg', 'desc': 'Light cotton fabric'},
        {'id': 15, 'name': 'Baby dress', 'price': 149.99, 'image': 'dresses/dress15.jpg', 'desc': 'Elegant silk'}
    ]
}

CATEGORIES = ['perfumes', 'gadgets', 'watches', 'dresses']

@app.route('/')
def index():
    return render_template('index.html', categories=CATEGORIES, products=PRODUCTS)

@app.route('/category/<cat>')
def category(cat):
    return render_template('index.html', category=cat, products=PRODUCTS, categories=CATEGORIES)

@app.route('/product/<int:pid>')
def product(pid):
    for cat in PRODUCTS:
        for p in PRODUCTS[cat]:
            if p['id'] == pid:
                return render_template('product.html', product=p)
    return 'Product not found', 404

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    data = request.json
    if 'cart' not in session:
        session['cart'] = []
    session['cart'].append(data)
    session.modified = True
    return jsonify({'status': 'added'})

@app.route('/cart')
def cart():
    cart_items = session.get('cart', [])
    total = sum(item['price'] for item in cart_items)
    return render_template('cart.html', cart=cart_items, total=total)

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        # Get form data
        order_data = {
            'name': request.form.get('name', '').strip(),
            'phone': request.form.get('phone', '').strip(),
            'email': request.form.get('email', '').strip(),
            'address': request.form.get('address', '').strip(),
            'state': request.form.get('state', '').strip(),
            'country': request.form.get('country', '').strip(),
            'zipcode': request.form.get('zipcode', '').strip(),
            'payment_method': request.form.get('payment_method', ''),
            'cart_items': session.get('cart', []),
            'total': sum(item['price'] for item in session.get('cart', []))
        }
        
        # Validation
        errors = validate_order(order_data)
        
        if not errors:
            # Simulate order processing
            session['order_success'] = order_data
            session['cart'] = []  # Clear cart
            session.modified = True
            return render_template('order_success.html', order=order_data)
        else:
            return render_template('checkout.html', errors=errors, order_data=order_data, 
                                 cart=session.get('cart', []), total=sum(item['price'] for item in session.get('cart', [])))
    
    cart_items = session.get('cart', [])
    total = sum(item['price'] for item in cart_items)
    return render_template('checkout.html', cart=cart_items, total=total)

@app.route('/order-success')
def order_success():
    order = session.get('order_success', {})
    return render_template('order_success.html', order=order)

def validate_order(data):
    errors = {}
    
    # Name validation
    if not data['name'] or len(data['name']) < 2:
        errors['name'] = 'Name must be at least 2 characters'
    
    # Phone validation (10-15 digits) - FIXED REGEX
    phone_pattern = re.compile(r'^\+?[\d\s-]{10,15}$')
    if not data['phone'] or not phone_pattern.match(data['phone']):
        errors['phone'] = 'Enter valid phone number (10-15 digits)'
    
    # Email validation - FIXED REGEX
    email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    if not data['email'] or not email_pattern.match(data['email']):
        errors['email'] = 'Enter valid email address'
    
    # Address validation
    if not data['address'] or len(data['address']) < 5:
        errors['address'] = 'Address must be at least 5 characters'
    
    # State validation
    if not data['state'] or len(data['state']) < 2:
        errors['state'] = 'State must be at least 2 characters'
    
    # Country validation
    if not data['country']:
        errors['country'] = 'Please select country'
    
    # Zipcode validation - FIXED REGEX
    zip_pattern = re.compile(r'^\d{5,10}$')
    if data['zipcode'] and not zip_pattern.match(data['zipcode']):
        errors['zipcode'] = 'Enter valid zipcode (5-10 digits)'
    
    # Payment method validation
    if not data['payment_method']:
        errors['payment_method'] = 'Please select payment method'
    
    return errors

if __name__ == '__main__':
    app.run(debug=True)

