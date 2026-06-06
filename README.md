# 🛡️ CyberShield — MicroGrid Cyber Security Platform

A full-stack Django web application for simulating and monitoring cyber attacks on microgrid power systems.

## Tech Stack
- **Backend**: Python 3.11.9, Django 4.2.7
- **Database**: MySQL 8.x
- **Frontend**: Bootstrap 5.3, Chart.js 4, Font Awesome 6
- **PDF Reports**: ReportLab
- **ML Analysis**: scikit-learn, pandas, numpy

## Project Structure
```
microgrid_project/
├── microgrid/              # Main Django project
├── accounts/               # Login, Register, Logout
├── microgrid_config/       # DGs, Loads, Controllers
├── cyber_network/          # Network topologies, simulations
├── threat_scenarios/       # MITRE ATT&CK scenarios
├── data_monitoring/        # Sensor readings, device status
├── analysis/               # Correlation & statistical analysis
├── security_mgmt/          # IDS, anomaly detection, redundancy
├── reports/                # PDF & CSV report generation
├── dashboard/              # Overview dashboard
├── templates/              # All HTML templates
├── static/                 # Static files
└── generate_data.py        # Sample data generator
```

## Installation & Setup

### Step 1: Prerequisites
- Python 3.11.9
- MySQL 8.x
- pip

### Step 2: Clone & Setup
```bash
mkdir microgrid_project && cd microgrid_project
python -m venv venv
venv\Scripts\activate  # Windows
pip install django==4.2.7 mysqlclient==2.2.0 pillow==10.1.0 reportlab==4.0.7 pandas==2.1.3 numpy==1.26.2 scikit-learn==1.3.2 matplotlib==3.8.2 seaborn==0.13.0 django-crispy-forms==2.1 crispy-bootstrap5==0.7 django-extensions==3.2.3 python-decouple==3.8 whitenoise==6.6.0
```

### Step 3: MySQL Setup
```sql
CREATE DATABASE microgrid_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'microgrid_user'@'localhost' IDENTIFIED BY 'MicroGrid@2024';
GRANT ALL PRIVILEGES ON microgrid_db.* TO 'microgrid_user'@'localhost';
FLUSH PRIVILEGES;
```

### Step 4: Run
```bash
python manage.py makemigrations accounts microgrid_config cyber_network threat_scenarios data_monitoring analysis security_mgmt reports dashboard
python manage.py migrate
python generate_data.py
python manage.py runserver
```

### Step 5: Access
- **URL**: http://127.0.0.1:8000
- **Admin**: `admin` / `Admin@123`
- **User**: `testuser` / `User@123`

## Features by Role

### Admin
- Full CRUD on all modules
- Run attack simulations
- Configure IDS, anomaly detection, redundancy
- Generate & download PDF/CSV reports

### User
- View microgrid structure
- View simulation results & alerts
- Monitor real-time sensor data
- View analysis results
- Download reports (if permitted)
```

---

### Complete File Structure Summary
```
microgrid_project/
├── venv/
├── microgrid/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/
│   ├── models.py, views.py, urls.py, forms.py, admin.py
├── microgrid_config/
│   ├── models.py, views.py, urls.py, forms.py, admin.py
├── cyber_network/
│   ├── models.py, views.py, urls.py, forms.py, admin.py
├── threat_scenarios/
│   ├── models.py, views.py, urls.py, forms.py, admin.py
├── data_monitoring/
│   ├── models.py, views.py, urls.py, forms.py, admin.py
├── analysis/
│   ├── models.py, views.py, urls.py, admin.py
├── security_mgmt/
│   ├── models.py, views.py, urls.py, forms.py, admin.py
├── reports/
│   ├── models.py, views.py, urls.py, admin.py
├── dashboard/
│   ├── views.py, urls.py
├── templates/
│   ├── base.html
│   ├── accounts/login.html, register.html
│   ├── microgrid_config/list.html, add_dg.html, add_load.html, add_controller.html, add_config.html
│   ├── cyber_network/list.html, add_topology.html, add_simulation.html
│   ├── threat_scenarios/list.html, add_scenario.html, detail.html
│   ├── data_monitoring/list.html, add_reading.html, add_device.html
│   ├── analysis/index.html, run.html
│   ├── security_mgmt/index.html, add_ids.html, add_anomaly.html, add_redundancy.html
│   ├── reports/index.html, generate.html
│   └── dashboard/index.html
├── static/
├── media/
├── generate_data.py
├── manage.py
└── README.md