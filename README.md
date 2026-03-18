# ShopDjango — Django E-commerce Project

A full-featured e-commerce web app built with **Django 4.2** and **Tailwind CSS**.

---

## Features

- Product listing with category filter & search
- Product detail page with related products
- Add to cart / update quantity / remove items
- Checkout with delivery address (Cash on Delivery)
- Order history with status tracking
- User registration, login, logout (Django built-in auth)
- Django Admin panel to manage products, categories, orders
- Cart item count badge in navbar (context processor)
- Flash messages for all user actions

---

## Project Structure

```
ecommerce_project/
├── manage.py
├── requirements.txt
├── ecommerce_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── store/
│   ├── models.py          # Category, Product, Cart, Order, OrderItem
│   ├── views.py           # All store views
│   ├── urls.py
│   ├── admin.py
│   ├── context_processors.py   # cart_count injected into all templates
│   └── fixtures/
│       └── initial_data.json   # Sample products to load
├── users/
│   ├── views.py           # login, register, logout
│   ├── urls.py
│   └── forms.py           # RegisterForm with Tailwind classes
└── templates/
    ├── base.html
    ├── home.html
    ├── product_detail.html
    ├── cart.html
    ├── checkout.html
    ├── order_success.html
    ├── order_history.html
    ├── login.html
    └── register.html
```

---

## Setup Instructions

### 1. Create & activate a virtual environment

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

> `Pillow` is required for `ImageField` on the Product model.

### 3. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create a superuser (for Django Admin)

```bash
python manage.py createsuperuser
```

### 5. Load sample data (optional)

```bash
python manage.py loaddata store/fixtures/initial_data.json
```

This loads 3 categories (Electronics, Clothing, Books) and 7 sample products.

### 6. Create required directories

```bash
mkdir -p media/products static/css static/js
```

### 7. Run the development server

```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

Admin panel: http://127.0.0.1:8000/admin

---

## URL Reference

| URL | View | Auth Required |
|-----|------|---------------|
| `/` | Home / product listing | No |
| `/product/<id>/` | Product detail | No |
| `/cart/` | View cart | Yes |
| `/cart/add/<id>/` | Add to cart | Yes |
| `/cart/remove/<id>/` | Remove from cart | Yes |
| `/cart/update/<id>/` | Update quantity | Yes |
| `/checkout/` | Checkout | Yes |
| `/order/success/<id>/` | Order confirmation | Yes |
| `/orders/` | Order history | Yes |
| `/login/` | Login | No |
| `/logout/` | Logout | Yes |
| `/register/` | Register | No |
| `/admin/` | Django Admin | Superuser |

---

## Adding Products via Admin

1. Go to http://127.0.0.1:8000/admin
2. Log in with your superuser credentials
3. Click **Categories** → Add category (e.g. "Electronics", slug: "electronics")
4. Click **Products** → Add product, fill in name, price, stock, image, category
5. Make sure **Available** is checked

---

## Customisation Tips

- **Currency symbol**: Search `₹` in templates and replace with your symbol
- **Site name**: Search `ShopDjango` in `base.html` and templates
- **Add Stripe/Razorpay**: Replace the checkout POST logic in `store/views.py → checkout()`
- **Switch to PostgreSQL**: Update `DATABASES` in `settings.py` and `pip install psycopg2-binary`
- **Production**: Set `DEBUG=False`, configure `ALLOWED_HOSTS`, use `python manage.py collectstatic`
