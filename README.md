# CozyCorner – E-Commerce Website

**Make Every Corner Feel Like Home.**

CozyCorner is a Django-based e-commerce website for exploring and purchasing beautiful home accessories. It provides a simple and user-friendly shopping experience with product browsing, cart management, customer accounts, and order tracking.

## Features

### Customer Features
- Home page with featured categories and products
- Browse products and filter by category
- Search products by name
- View individual product details
- User registration and login
- Customer profile management
- Add products to cart
- Update product quantities and remove items
- Checkout and place orders
- View order history and order details
- Contact form
- About Us page

### Admin Features
- Manage product categories
- Add, edit, and delete products
- Upload product images
- View customer profiles
- Manage orders and update order status
- View customer contact messages

## Technologies Used

- Python
- Django
- PostgreSQL
- HTML5
- CSS3
- Bootstrap 5
- Bootstrap Icons
- JavaScript

## Project Structure

text
simple_ecom/
│
├── accounts/
├── cart/
├── contact/
├── core/
├── orders/
├── products/
│
├── media/
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── accounts/
│   ├── cart/
│   ├── contact/
│   ├── orders/
│   ├── products/
│   ├── about.html
│   ├── base.html
│   └── home.html
│
├── simple_ecom/
├── manage.py
└── README.md


## Installation and Setup

### 1. Clone the Repository


git clone YOUR_REPOSITORY_URL
cd simple_ecom


### 2. Create a Virtual Environment


python -m venv venv


### 3. Activate the Virtual Environment

Windows:


venv\Scripts\activate


### 4. Install Dependencies


pip install django psycopg2-binary pillow django-bootstrap5


### 5. Configure PostgreSQL

Create a PostgreSQL database and configure the database name, username, password, host, and port in `simple_ecom/settings.py`.

Keep secret credentials out of GitHub. Use environment variables for production.

### 6. Apply Migrations


python manage.py makemigrations
python manage.py migrate


### 7. Create an Admin Account


python manage.py createsuperuser


### 8. Run the Development Server


python manage.py runserver


Open the website:

http://127.0.0.1:8000/

Admin panel:

http://127.0.0.1:8000/admin/

## Database

CozyCorner uses PostgreSQL to store:

- Customer information
- Product categories
- Product details
- Shopping cart items
- Orders and order items
- Contact messages

## Design Theme

The website uses a premium sage-green and ivory colour palette.

- Sage Green: `#64765B`
- Soft Sage: `#E8EBDD`
- Ivory: `#F8F7F0`
- Forest Green: `#30382D`
- Warm Beige: `#C7B99F`

## Future Improvements

- Online payment gateway integration
- Email notifications for orders
- Product reviews and ratings
- Wishlist functionality
- Advanced product filtering
- Order tracking updates

## Author

Developed as a Django E-Commerce project.

**Project Name:** CozyCorner

**Tagline:** Make Every Corner Feel Like Home.