# <div align="center">
# 
# # 📦 OrderBoard CRM
# 
# #### **Smart Order Management System**
# 
# *Automated order tracking with intelligent "Next Action" recommendations*
#
# [![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
# [![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
# [![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
# [![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
# 
# </div>

---

## 📋 Overview

OrderBoard is a modern, feature-rich CRM built with **Django 5.x** for sales managers who need smart order management. It tracks clients, products, and orders with **automatic KPI calculations** and **intelligent workflow recommendations**.

> 🎯 **One-click deployment • Real-time dashboards • Smart automation**

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 📊 **Smart Dashboard** | Real-time KPI overview (Total Orders, Active Clients, Pending Actions) |
| 🤖 **AI Next Action** | Automatically suggests next steps based on order status & payment dates |
| ⚡ **Dynamic Forms** | Add multiple products on-the-fly without page reloads |
| 📄 **Export Tools** | Generate professional PDFs & export data as CSV |
| 🎨 **Modern UI** | Clean, responsive interface with Bootstrap 5 & Inter typography |
| 🐳 **Docker Ready** | Fully containerized with PostgreSQL for instant deployment |

---

## 🛠 Tech Stack

```
Backend          → Python 3.11 + Django 5.x
Database         → PostgreSQL 15
Frontend         → HTML5 + Bootstrap 5 + Vanilla JavaScript
PDF Generation   → ReportLab
Server           → Gunicorn
DevOps           → Docker & Docker Compose
```

---

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# 1. Clone repository
git clone https://github.com/your-username/orderboard.git
cd orderboard

# 2. Create environment file
cp .env.example .env

# 3. Start services
docker-compose up --build

# 4. Initialize database (in new terminal)
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser

# 5. Open browser
# → http://localhost:8000
```

### Option 2: Local Development

```bash
# 1. Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate on Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure database
# Update .env with DB_HOST=localhost

# 4. Run migrations & server
python manage.py migrate
python manage.py runserver

# 5. Access at http://localhost:8000
```

---

## 📁 Project Structure

```
orderboard/
├── 📂 config/                 # Django configuration
│   ├── settings.py           # Main settings
│   ├── urls.py               # URL routing
│   └── wsgi.py               # Production server
│
├── 📂 core/                   # Main application
│   ├── models.py             # Data models (Client, Order, Product)
│   ├── views.py              # Views & controllers
│   ├── forms.py              # Django forms
│   ├── services.py           # Business logic (exports, calculations)
│   ├── admin.py              # Admin interface
│   ├── urls.py               # App routing
│   └── 📂 templates/         # HTML templates
│       └── 📂 core/
│           ├── dashboard.html
│           └── order_create.html
│
├── 📂 static/                 # CSS, JS, images
├── 📂 media/                  # User uploads (invoices)
├── 📄 manage.py              # Django CLI
├── 📄 Dockerfile             # Docker image
├── 📄 docker-compose.yml     # Compose configuration
├── 📄 requirements.txt        # Python dependencies
└── 📄 README.md              # This file
```

---

## ⚙️ Environment Variables

Create a `.env` file with the following variables:

```env
# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=orderboard_db
DB_USER=postgres
DB_PASSWORD=your_secure_password
DB_HOST=db              # 'localhost' for local development
DB_PORT=5432

# Django
DEBUG=False
SECRET_KEY=your-very-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1,yourdomain.com

# Admin
ADMIN_USERNAME=admin
ADMIN_PASSWORD=secure_password
```

---

## 📊 Data Models

### Core Entities

- **Client** - Customer information
- **Product** - Catalog of available products
- **Order** - Sales orders with automatic next-action suggestions
- **OrderItem** - Products included in each order

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 🐛 Troubleshooting

### Docker Issues
```bash
# Clear everything and rebuild
docker-compose down -v
docker-compose up --build

# View logs
docker-compose logs -f web
```

### Database Issues
```bash
# Reset migrations
docker-compose exec web python manage.py migrate zero core
docker-compose exec web python manage.py migrate
```

### Permission Denied Errors
```bash
# Fix file permissions
docker-compose exec web chmod -R 755 media/
```

---


## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Made with ❤️ by the OrderBoard team**

⭐ If you find this project useful, please consider giving it a star!

</div>