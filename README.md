# Jewelry Backend API (Django REST Framework)

This continues from **Step 10** of your guide. Everything below Models is
already written for you: Serializers, Views, URLs, Filters, Sorting, and
JWT Login.

## Folder structure (matches your guide)

```
Jewelry_Backend/
└── jewelry_api/            <- unzip this into your project folder
    ├── manage.py
    ├── requirements.txt
    ├── jewelry_api/         <- settings package
    │   ├── settings.py
    │   ├── urls.py
    │   ├── wsgi.py
    │   └── asgi.py
    ├── products/            <- Product + Category models, API
    │   ├── models.py
    │   ├── serializers.py
    │   ├── filters.py
    │   ├── permissions.py
    │   ├── views.py
    │   ├── urls.py
    │   ├── admin.py
    │   └── fixtures/sample_data.json
    └── users/               <- Register + JWT Login
        ├── serializers.py
        ├── views.py
        └── urls.py
```

## Step 1 — Copy files in

Unzip and copy the `jewelry_api` folder into your `Jewelry_Backend` folder
(the one that already has your `env` virtual environment), replacing what
`django-admin startproject` and `startapp products` generated.

## Step 2 — Activate your virtual environment

```
env\Scripts\activate
```

## Step 3 — Install dependencies

```
pip install -r requirements.txt
```

This installs Django, DRF, SimpleJWT (for login tokens), django-filter
(for price/metal filtering), and django-cors-headers (so any frontend can
call your API).

## Step 4 — Add apps to settings (already done in this project)

`INSTALLED_APPS` already includes `rest_framework`, `rest_framework_simplejwt`,
`django_filters`, `corsheaders`, `products`, and `users`.

## Step 5 — Create the database

```
python manage.py makemigrations
python manage.py migrate
```

## Step 6 — Create an admin user (needed to add/edit/delete products)

```
python manage.py createsuperuser
```
Follow the prompts (username, email, password).

## Step 7 — Load sample data (optional, quick way to get test products)

```
python manage.py loaddata sample_data
```

## Step 8 — Run the server

```
python manage.py runserver
```

Visit `http://127.0.0.1:8000/admin/` and log in with your superuser to see
your Products and Categories in a nice admin UI.

## Step 9 — Test in Postman

**Get all products**
```
GET http://127.0.0.1:8000/api/products/
```

**Get one product**
```
GET http://127.0.0.1:8000/api/products/1/
```

**Filter by price range**
```
GET http://127.0.0.1:8000/api/products/?min_price=100&max_price=1000
```

**Filter by metal**
```
GET http://127.0.0.1:8000/api/products/?metal=gold
```

**Sort**
```
GET http://127.0.0.1:8000/api/products/?sort=price_low
GET http://127.0.0.1:8000/api/products/?sort=price_high
GET http://127.0.0.1:8000/api/products/?sort=latest
GET http://127.0.0.1:8000/api/products/?sort=popularity
```

**All categories**
```
GET http://127.0.0.1:8000/api/categories/
```

**Products in one category**
```
GET http://127.0.0.1:8000/api/categories/1/products/
```

**Register a user**
```
POST http://127.0.0.1:8000/api/users/register/
Body (JSON):
{
  "username": "testuser",
  "email": "test@example.com",
  "password": "SecurePass123"
}
```

**Login (get JWT token)**
```
POST http://127.0.0.1:8000/api/users/login/
Body (JSON):
{
  "username": "testuser",
  "password": "SecurePass123"
}
```
Response gives you `access` and `refresh` tokens.

**Add/update/delete a product (admin only)**
```
POST/PUT/DELETE http://127.0.0.1:8000/api/products/
Headers:
  Authorization: Bearer <access_token_of_an_admin/staff_user>
```
Only staff/admin accounts can create, update, or delete products —
regular registered users can only read (GET).

## Step 10 — Deploy

Push this to GitHub, then deploy on Railway/Render/PythonAnywhere. Before
deploying:
- Set `DJANGO_DEBUG=False` and a real `DJANGO_SECRET_KEY` as environment variables
- Set `DJANGO_ALLOWED_HOSTS` to your deployed domain
- Run `python manage.py collectstatic` if serving static files
- Use `gunicorn jewelry_api.wsgi` as your start command

## Step 11 — Record demo + submit

Follow your task's submission steps: GitHub repo → Postman demo video →
LinkedIn post tagging @InfoBharatInterns.

**Note:** the task PDF lists the deadline as 15/07/2026, which has already
passed as of today (21/07/2026) — check with IBI on whether it's been
extended before submitting.
