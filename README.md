# Mon cahier de français

Needs Python 3.10+ and Docker (or your own PostgreSQL).

    docker compose up -d
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Open http://127.0.0.1:8000/. Tests: `python manage.py test`.

Without Docker, create a database and user (both `cahier`, password `cahier`)
or set the POSTGRES_* environment variables. The user needs CREATEDB to run tests.

This setup is for local use: there is no login on the notebook.
