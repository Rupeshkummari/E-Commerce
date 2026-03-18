# NexStore - Beginner-Friendly E-Commerce Application

A clean, modern, and beginner-friendly e-commerce web application built with **Python Flask** and **SQLite**. This project is designed to be easily explainable in interviews and showcases clean code practices.

## 🚀 Key Features
- **Product Catalog**: Dynamic list of 10+ unique products fetched from an SQLite database.
- **User Authentication**: Secure registration and login for a personalized experience.
- **Wishlist**: Users can save their favorite items to a dedicated wishlist.
- **Shopping Cart**: Fully functional cart using Flask sessions (add, remove, update quantities).
- **Admin Dashboard**: Manage orders and view product inventory.
- **Premium UI**: Modern design using CSS variables, Google Fonts, and responsive layouts.
- **Flash Messages**: Real-time feedback for user actions.

## 📸 Product Showcase (10 Unique Items)
<table>
  <tr>
    <td><img src="static/img/smartphone.png" width="200"><br><b>Smartphone X</b></td>
    <td><img src="static/img/laptop.png" width="200"><br><b>Pro Laptop</b></td>
    <td><img src="static/img/headphones.png" width="200"><br><b>Wireless Headphones</b></td>
    <td><img src="static/img/watch.png" width="200"><br><b>Smart Watch</b></td>
  </tr>
  <tr>
    <td><img src="static/img/mouse.png" width="200"><br><b>Gaming Mouse</b></td>
    <td><img src="static/img/keyboard.png" width="200"><br><b>Gaming Keyboard</b></td>
    <td><img src="static/img/monitor.png" width="200"><br><b>Ultra Monitor</b></td>
    <td><img src="static/img/webcam.png" width="200"><br><b>HD Webcam</b></td>
  </tr>
  <tr>
    <td><img src="static/img/tablet.png" width="200"><br><b>Power Tablet</b></td>
    <td><img src="static/img/speaker.png" width="200"><br><b>Bass Speakers</b></td>
    <td colspan="2"></td>
  </tr>
</table>

## 🖼️ App Screenshots

### Home Page
![Home Page](docs/screenshots/home.png)

### User Authentication
![Login Page](docs/screenshots/login.png)
![Register Page](docs/screenshots/register.png)

### Shopping Cart
![Cart Page](docs/screenshots/cart.png)

### Wishlist Page
![Wishlist Page](docs/screenshots/wishlist.png)

### Admin Dashboard
![Admin Dashboard](docs/screenshots/admin_dashboard.png)

## 🛠️ Technology Stack
- **Backend**: Python Flask
- **Database**: SQLite (SQLAlchemy ORM)
- **Frontend**: HTML5, CSS3, Jinja2 Templates
- **Styling**: Vanilla CSS (Premium design system)

## 🚦 Quick Start (Local Setup)

### 1. Initialize Project Environment
To run this project, ensure you have Python installed.

**Project Folder**: `E-Comme`
**Main App File**: `app.py`

```powershell
# Step A: Install dependencies
pip install -r requirements.txt

# Step B: Run the Application
python app.py
```
Access the app at: `http://127.0.0.1:5000`

## 🔑 Login Credentials

### Admin Panel
- **URL**: `/admin/login`
- **Username**: `admin`
- **Password**: `password123`

### Test User
- **Email**: `test@example.com`
- **Password**: `password`

## 📁 Project Structure
```text
NexStore-Ecommerce/
├── static/                # Static assets (CSS, Images)
├── templates/             # Jinja2 HTML templates
├── app.py                 # Main Flask Application
├── models.py              # Database Models
├── requirements.txt       # Project dependencies
└── shop.db                # SQLite Database (Auto-generated)
```

## 👨‍💻 Developer
**Rupesh K**
- **GitHub**: [Rupeshkummari](https://github.com/Rupeshkummari)
- **LinkedIn**: [kummari-rupesh-76325a251](https://linkedin.com/in/kummari-rupesh-76325a251)
- **Email**: rupeshkummari223@gmail.com
