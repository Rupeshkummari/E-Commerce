import os
from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
from functools import wraps
from models import db, Product, Order, OrderItem, Admin, User, Wishlist

app = Flask(__name__)
app.secret_key = os.urandom(24)

# User required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('user_id'):
            flash("Please log in to access this feature.", "warning")
            return redirect(url_for('user_login'))
        return f(*args, **kwargs)
    return decorated_function

# Admin required decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('is_admin'):
            flash("Please log in as an admin to access this page.", "warning")
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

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
            Product(name="Gaming Keyboard", description="Mechanical keyboard with custom switches.", price=8999.00, stock=12, image_url='img/keyboard.png'),
            Product(name="Ultra Monitor", description="4K resolution with HDR support.", price=34999.00, stock=8, image_url='img/monitor.png'),
            Product(name="HD Webcam", description="1080p 60fps for clear video calls.", price=5500.00, stock=15, image_url='img/webcam.png'),
            Product(name="Power Tablet", description="Versatile tablet for productivity and creativity.", price=42999.00, stock=10, image_url='img/tablet.png'),
            Product(name="Bass Speakers", description="Deep bass and clear high-frequency sound.", price=12999.00, stock=18, image_url='img/speaker.png'),
        ]
        db.session.bulk_save_objects(products)
        
        # Seed Admin
        admin = Admin(username="admin", password="password123")
        db.session.add(admin)
        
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

# Admin Routes
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        admin = Admin.query.filter_by(username=username, password=password).first()
        if admin:
            session['is_admin'] = True
            session['admin_user'] = admin.username
            flash("Welcome, Admin!", "success")
            return redirect(url_for('admin_dashboard'))
        else:
            flash("Invalid credentials!", "error")
            
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    products = Product.query.all()
    return render_template('admin_dashboard.html', orders=orders, products=products)

@app.route('/admin/logout')
def admin_logout():
    session.pop('is_admin', None)
    session.pop('admin_user', None)
    flash("Logged out successfully.", "success")
    return redirect(url_for('home'))

# User Auth Routes
@app.route('/register', methods=['GET', 'POST'])
def user_register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(email=email).first():
            flash("Email already registered!", "error")
        else:
            new_user = User(name=name, email=email, password=password)
            db.session.add(new_user)
            db.session.commit()
            flash("Registration successful! Please log in.", "success")
            return redirect(url_for('user_login'))
            
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def user_login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email, password=password).first()
        if user:
            session['user_id'] = user.id
            session['user_name'] = user.name
            flash(f"Welcome back, {user.name}!", "success")
            return redirect(url_for('home'))
        else:
            flash("Invalid email or password!", "error")
            
    return render_template('login.html')

@app.route('/logout')
def user_logout():
    session.pop('user_id', None)
    session.pop('user_name', None)
    flash("You have been logged out.", "success")
    return redirect(url_for('home'))

# Wishlist Routes
@app.route('/wishlist')
@login_required
def view_wishlist():
    user_id = session.get('user_id')
    items = Wishlist.query.filter_by(user_id=user_id).all()
    return render_template('wishlist.html', items=items)

@app.route('/add_to_wishlist/<int:product_id>')
@login_required
def add_to_wishlist(product_id):
    user_id = session.get('user_id')
    if not Wishlist.query.filter_by(user_id=user_id, product_id=product_id).first():
        new_item = Wishlist(user_id=user_id, product_id=product_id)
        db.session.add(new_item)
        db.session.commit()
        flash("Added to wishlist!", "success")
    else:
        flash("Item already in wishlist!", "info")
    return redirect(request.referrer or url_for('home'))

@app.route('/remove_from_wishlist/<int:product_id>')
@login_required
def remove_from_wishlist(product_id):
    user_id = session.get('user_id')
    item = Wishlist.query.filter_by(user_id=user_id, product_id=product_id).first()
    if item:
        db.session.delete(item)
        db.session.commit()
        flash("Removed from wishlist.", "success")
    return redirect(url_for('view_wishlist'))

if __name__ == '__main__':
    app.run(debug=True)
