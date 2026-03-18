# NexStore - Beginner-Friendly E-Commerce Application

A clean, modern, and beginner-friendly e-commerce web application built with **Python Flask** and **SQLite**. This project is designed to be easily explainable in interviews and showcases clean code practices.

## 🚀 Key Features
- **Product Catalog**: Dynamic list of products fetched from an SQLite database.
- **Product Details**: Dedicated pages for each product with detailed descriptions.
- **Shopping Cart**: Fully functional cart using Flask sessions (add, remove, update quantities).
- **Order Processing**: Simulate order placement with a clean summary page.
- **Premium UI**: Modern design using CSS variables, Google Fonts, and responsive layouts.
- **Flash Messages**: Real-time feedback for user actions (e.g., "Item added to cart").

## 🛠️ Technology Stack
- **Backend**: Python Flask
- **Database**: SQLite (SQLAlchemy ORM)
- **Frontend**: HTML5, CSS3, Jinja2 Templates
- **Styling**: Vanilla CSS (Premium design system)

## 📁 Project Structure

```text
NexStore-Ecommerce/
├── venv/                  # Virtual environment (Python dependencies)
├── static/                # Static assets
│   ├── css/
│   │   └── style.css      # Premium UI styling
│   └── img/               # Product images (.png)
├── templates/             # Jinja2 HTML templates
│   ├── layout.html        # Base template (Navbar/Footer)
│   ├── home.html          # Product listing page
│   ├── product.html       # Product details page
│   ├── cart.html          # Shopping cart page
│   └── order_summary.html # Success & summary page
├── app.py                 # Main Flask Application (Routes & Logic)
├── models.py              # Database Models (SQLAlchemy)
├── requirements.txt       # Project dependencies
└── shop.db                # SQLite Database (Auto-generated)
```

## 🚦 Quick Start (Local Setup)

To run this project on your machine, follow these steps in your Terminal/Command Prompt.

### 1. Initialize Project Environment
To keep your system clean, we use a virtual environment named **`venv`**.

**Project Folder**: `E-Comme` (Rename to `NexStore-Ecommerce` if desired)
**Main App File**: `app.py`

```powershell
# Step A: Create the virtual environment
python -m venv venv

# Step B: Activate the environment (Required before running)
# On Windows (CMD/PowerShell):
.\venv\Scripts\activate

# Step C: Install dependencies
pip install -r requirements.txt
```

### 2. Run the Application in CMD
Once the environment is active, run the following command:
```powershell
python app.py
```
Access the app at: `http://127.0.0.1:5000`

## 💡 Notes for Interviews
- **Database**: Explains the choice of SQLite for simplicity and persistence.
- **Session Management**: Demonstrates how to handle user-specific data like carts without complex authentication initially.
- **Clean Architecture**: Separation of models and routes for better maintainability.

---

## 👨‍💻 Developer

**Rupesh K**
- **GitHub**: [Rupeshkummari](https://github.com/Rupeshkummari)
- **LinkedIn**: [kummari-rupesh-76325a251](https://linkedin.com/in/kummari-rupesh-76325a251)
- **Email**: rupeshkummari223@gmail.com

---

