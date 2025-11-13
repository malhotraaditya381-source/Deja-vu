# Deja-vu (Django E-commerce Demo)

A Souled Store–style e-commerce demo built with Django. Includes:
- User site (login/signup, categories, product pages, cart, checkout, orders)
- Simple Admin Dashboard (custom views) + Django Admin
- Image upload support (media)
- SQLite DB, Bootstrap 5 dark theme

Requirements:
- Python 3.11+
- Django (install with pip)

Quickstart:
1. Clone repo and cd into project root.
2. Create and activate virtualenv:
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
3. Install Django:
   pip install django
4. Run migrations:
   python manage.py makemigrations
   python manage.py migrate
5. Seed sample data (creates admin user admin/adminpass):
   python manage.py seed_data
6. Create superuser if desired:
   python manage.py createsuperuser
7. Run server:
   python manage.py runserver
8. Go to:
   - http://127.0.0.1:8000/ (welcome page)
   - http://127.0.0.1:8000/home/ (user site; requires login)
   - http://127.0.0.1:8000/dashboard/ (admin dashboard; staff only)
   - http://127.0.0.1:8000/admin/ (Django admin)

Media files uploaded via admin are stored in /media/ (development only).

Notes and next steps:
- Add image upload fields to product creation form in the dashboard.
- Add search, wishlist, pagination, and email notifications for production usage.
- Replace SECRET_KEY and DEBUG settings before deploying.
