"# Secure-Bank" 
# SecureBank :— Flask Full-Stack Banking Web App

SecureBank is a modern, full-stack banking web application built with **Python Flask** and **SQLAlchemy**. It includes secure PIN-based authentication (hashed), core banking operations (deposit/withdraw), transaction history with pagination, a Chart.js dashboard, and an admin panel with CSV export.

## Features
- User Register / Login / Logout (PIN hashing with Werkzeug)
- Deposit & Withdraw with balance validation
- Dashboard with balance card + Chart.js trend chart
- Transaction history (paginated)
- Admin panel: view users, delete users, export users to CSV
- Clean project structure using Flask Blueprints (MVC-style)
- Responsive UI (Bootstrap)

## Tech Stack
- Backend: Flask, SQLAlchemy
- DB: SQLite (local) / PostgreSQL-ready via `DATABASE_URL`
- Frontend: HTML, CSS, Vanilla JS, Chart.js, Bootstrap

---

## Project Structure
```text
BankSystem/
├── app.py
├── config.py
├── requirements.txt
├── models/
│   ├── __init__.py
│   ├── user.py
│   └── transaction.py
├── routes/
│   ├── __init__.py
│   ├── auth.py
│   ├── banking.py
│   └── admin.py
├── utils/
│   ├── __init__.py
│   └── decorators.py
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── history.html
│   └── admin.html
└── static/
    ├── css/style.css
    └── js/chart-config.js



---

## Requirements
       - Python 3.10+ recommended
       - pip
       - Install dependencies:

---

pip install -r requirements.txt




```md
# SecureBank (Option B) — Flask Full-Stack Banking Web App

SecureBank is a modern, full-stack banking web application built with **Python Flask** and **SQLAlchemy**. It includes secure PIN-based authentication (hashed), core banking operations (deposit/withdraw), transaction history with pagination, a Chart.js dashboard, and an admin panel with CSV export.

## Features
- User Register / Login / Logout (PIN hashing with Werkzeug)
- Deposit & Withdraw with balance validation
- Dashboard with balance card + Chart.js trend chart
- Transaction history (paginated)
- Admin panel: view users, delete users, export users to CSV
- Clean project structure using Flask Blueprints (MVC-style)
- Responsive UI (Bootstrap)

## Tech Stack
- **Language:** Python 3
- **Backend:** Flask, SQLAlchemy
- **Database:** SQLite (local) / PostgreSQL-ready via `DATABASE_URL`
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Chart.js, Bootstrap 5
- **Server (prod):** Gunicorn

---

## Project Structure
```text
BankSystem/
├── app.py
├── config.py
├── requirements.txt
├── models/
│   ├── __init__.py
│   ├── user.py
│   └── transaction.py
├── routes/
│   ├── __init__.py
│   ├── auth.py
│   ├── banking.py
│   └── admin.py
├── utils/
│   ├── __init__.py
│   └── decorators.py
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── history.html
│   └── admin.html
└── static/
    ├── css/style.css
    └── js/chart-config.js
```

---

## Requirements
- Python 3.10+ recommended
- pip

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables (Optional)
You can run with defaults, but it’s better to set these:

- `SECRET_KEY` (recommended)
- `DATABASE_URL` (default: `sqlite:///banking.db`)
- `ADMIN_USERNAME` (default: `admin`)
- `ADMIN_PIN` (default: `1234`)

### Example (Windows PowerShell)
```powershell
$env:SECRET_KEY="change-me"
$env:ADMIN_USERNAME="admin"
$env:ADMIN_PIN="1234"
$env:DATABASE_URL="sqlite:///banking.db"
```

### Example (macOS/Linux)
```bash
export SECRET_KEY="change-me"
export ADMIN_USERNAME="admin"
export ADMIN_PIN="1234"
export DATABASE_URL="sqlite:///banking.db"
```

---

## How to Run (Local)

### Option 1 (Simple)
```bash
python app.py
```
Open:
- http://127.0.0.1:5000/

### Option 2 (Flask CLI)
```bash
flask --app app:create_app run --debug
```

---

## Default Accounts
On first run, the app automatically creates an admin user if it doesn’t exist.

- Admin username: `admin` (or `ADMIN_USERNAME`)
- Admin PIN: `1234` (or `ADMIN_PIN`)

---

## Main Pages / Routes
- Login: `/login`
- Register: `/register`
- Dashboard: `/dashboard`
- Transaction History: `/history`
- Admin Panel: `/admin`
- Balance API (chart): `/api/balance`

---

## Deployment Notes (Production)
### Use PostgreSQL in production
SQLite is fine for local development, but most cloud platforms use an ephemeral filesystem. Set `DATABASE_URL` to a PostgreSQL connection string in production.

### Gunicorn
This project uses an app factory (`create_app`). Start with:
```bash
gunicorn --factory app:create_app
```

---

## Troubleshooting
**Chart not showing data**
- Ensure you are logged in.
- Confirm the balance API works in browser:
  - `GET /api/balance`

**Admin not working**
- Make sure you logged in using the admin credentials.
- If you changed `ADMIN_USERNAME` / `ADMIN_PIN`, restart the app.

---

## License
Use this project freely for learning and portfolio purposes. Add a license file if you plan to distribute it publicly.
```
