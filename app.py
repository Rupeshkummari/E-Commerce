import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import db, Product, Order, OrderItem

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Database Configuration (SQLite)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'shop.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Initialize Database
with app.app_context():
    db.create_all()

# Helper function to seed data
def seed_data():
    if Product.query.count() == 0:
        products = [
            Product(name="Smartphone X", description="Latest generation smartphone with OLED display.", price=59999.00, stock=10, image_url='img/smartphone.png'),
            Product(name="Pro Laptop", description="High-performance laptop for professional work.", price=95000.00, stock=5, image_url='img/laptop.png'),
            Product(name="Wireless Headphones", description="Noise-canceling headphones with 40-hour battery life.", price=14999.00, stock=15, image_url='img/headphones.png'),
            Product(name="Smart Watch", description="Track your fitness and stay connected.", price=18500.00, stock=20, image_url='img/watch.png'),
            Product(name="Gaming Mouse", description="High-precision sensor with RGB lighting.", price=4500.00, stock=30, image_url='img/mouse.png'),
        ]
        db.session.bulk_save_objects(products)
        db.session.commit()

with app.app_context():
    seed_data()

# Routes
@app.route('/')
def home():
    products = Product.query.all()
    return render_template('home.html', products=products)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product.html', product=product)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)
    
    if 'cart' not in session:
        session['cart'] = {}
    
    cart = session.get('cart')
    pid = str(product_id)
    
    if pid in cart:
        cart[pid]['quantity'] += 1
    else:
        cart[pid] = {
            'name': product.name,
            'price': product.price,
            'quantity': 1
        }
    
    session['cart'] = cart
    flash(f"Added {product.name} to cart!", "success")
    return redirect(url_for('home'))

@app.route('/cart')
def view_cart():
    cart = session.get('cart', {})
    total_price = sum(item['price'] * item['quantity'] for item in cart.values())
    return render_template('cart.html', cart=cart, total_price=total_price)

@app.route('/update_cart/<int:product_id>/<action>')
def update_cart(product_id, action):
    cart = session.get('cart', {})
    pid = str(product_id)
    
    if pid in cart:
        if action == 'inc':
            cart[pid]['quantity'] += 1
        elif action == 'dec':
            if cart[pid]['quantity'] > 1:
                cart[pid]['quantity'] -= 1
            else:
                del cart[pid]
        elif action == 'remove':
            del cart[pid]
            
    session['cart'] = cart
    return redirect(url_for('view_cart'))

@app.route('/place_order')
def place_order():
    cart = session.get('cart', {})
    if not cart:
        flash("Your cart is empty!", "warning")
        return redirect(url_for('home'))
        
    total_amount = sum(item['price'] * item['quantity'] for item in cart.values())
    
    # Create Order
    new_order = Order(total_amount=total_amount)
    db.session.add(new_order)
    db.session.flush() # Get ID before commit
    
    for pid, details in cart.items():
        order_item = OrderItem(
            order_id=new_order.id,
            product_id=int(pid),
            quantity=details['quantity'],
            price_at_purchase=details['price']
        )
        db.session.add(order_item)
        
    db.session.commit()
    session['cart'] = {} # Clear cart
    
    return render_template('order_summary.html', order=new_order)

if __name__ == '__main__':
    app.run(debug=True)
