# CargoConnect

CargoConnect is a Django-based cargo and logistics web application for creating shipments, tracking deliveries, browsing cargo categories, and reviewing shipment activity from an admin dashboard.

## Features

- User registration, login, and logout
- Shipment booking with sender, receiver, cargo, transport, weight, and date details
- Unique shipment tracking IDs
- Public shipment status tracking
- Cargo categories for electronics, documents, furniture, clothing, food items, and other goods
- Admin dashboard with shipment totals, customer totals, monthly shipment charts, and recent shipments
- Responsive interface built with Django templates, CSS, JavaScript, and TypeScript

## Technology

- Python and Django
- SQLite
- HTML and CSS
- JavaScript and Chart.js
- TypeScript, compiled to `static/js`

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Node.js and npm

### Backend setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

The Django development server is configured with console email delivery in `config/settings.py`.

### TypeScript setup

```powershell
npm install
npm run build
```

The TypeScript build reads `static/ts/**/*.ts` and writes generated JavaScript to `static/js`.

## Main Routes

| Route | Purpose |
|---|---|
| `/` | CargoConnect home page and shipment tracking form |
| `/register/` | Create a customer account |
| `/login/` | Sign in |
| `/shipments/book/` | Book a shipment |
| `/track/` | Look up a shipment by tracking ID |
| `/products/` | Browse cargo categories |
| `/admin-dashboard/` | View shipment and customer activity |
| `/admin/` | Django administration |

## Shipment Statuses

Shipments move through these status stages:

1. Booked
2. Picked Up
3. In Transit
4. Out for Delivery
5. Delivered

## Project Structure

- `accounts/` - Registration and authentication views
- `shipments/` - Shipment model, form, and booking flow
- `tracking/` - Tracking lookup
- `dashboard/` - Home page, category pages, and admin dashboard
- `templates/` - Django HTML templates
- `static/css/` - Stylesheets
- `static/ts/` - TypeScript source files
- `static/js/` - Compiled JavaScript
- `config/` - Django project settings and URLs