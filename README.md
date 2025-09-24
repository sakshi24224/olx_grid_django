# OLX-like Grid in Django

A beginner-friendly Django project that renders an OLX-style product grid from a database model.

## Quick Start (Local – Windows/Mac/Linux)

1. **Install Python 3.11+** from https://www.python.org/downloads/ (tick *Add Python to PATH* on Windows).
2. Open **Terminal / PowerShell** in this folder (where `manage.py` is).
3. Create & activate a virtual environment:

**Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Make DB & run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Seed sample listings:
```bash
python manage.py seed
```

7. Run the server:
```bash
python manage.py runserver
```
Open http://127.0.0.1:8000/ in your browser.

8. (Optional) Admin panel:
```bash
python manage.py createsuperuser
```
Then visit http://127.0.0.1:8000/admin/

## No-Install Option (Replit)

1. Go to https://replit.com/ → Create Repl → Template: **Django**.
2. Upload this entire project (or import from GitHub).
3. In the shell:
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed
```
4. Click **Run** and open the webview URL.

## What’s inside

- `listings/models.py` → `Product` model (title, price, location, condition, category, image_url, posted_at)
- `listings/views.py` → `ProductListView` with search & pagination
- `templates/listings/index.html` → Bootstrap grid UI
- `listings/management/commands/seed.py` → adds sample products
- `admin.py` → quick CRUD via Django admin

## Notes

- This is a demo and **not affiliated with OLX**.
- Images are placeholders from `picsum.photos`.
- Timezone is set to `Asia/Kolkata`.

Good luck with your assessment!
