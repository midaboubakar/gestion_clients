# Gestion de clients (Django)

CRUD clients avec recherche, pagination, authentification et messages.

## Installation
    python -m venv venv
    source venv/bin/activate      # Windows : venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Ouvrir http://127.0.0.1:8000/ puis se connecter.
Admin : http://127.0.0.1:8000/admin/

## Tests
    python manage.py test
