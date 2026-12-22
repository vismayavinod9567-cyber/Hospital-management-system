# 🏥 Hospital Management System – Backend

A Hospital Management System Backend developed using **Python, Django, and Django REST Framework (DRF)**. This project provides RESTful APIs to manage hospital operations, including patient management, doctor management, appointment booking, and other healthcare-related services.

## 🚀 Features

- Patient Management
- Doctor Management
- Hospital Appointment Booking
- User Registration and Authentication
- RESTful API Development
- Database Management
- CRUD Operations
- API Testing

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Django
- **API Framework:** Django REST Framework
- **Database:** SQLite
- **API Testing:** Postman
- **Version Control:** Git & GitHub

## 📂 Project Structure

```text
Hospital-management-system/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── apps/
    ├── patients/
    ├── doctors/
    └── appointments/
```

*Note: Update the project structure according to your actual folders and Django apps.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vismayavinod9567-cyber/Hospital-management-system.git
```

### 2. Navigate to the Project Directory

```bash
cd Hospital-management-system
```

### 3. Create a Virtual Environment

```bash
python -m venv env
```

### 4. Activate Virtual Environment

**Windows:**

```bash
env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

The backend server will be available at:

```text
http://127.0.0.1:8000/
```

## 🧪 API Testing

APIs can be tested using **Postman** or the Django REST Framework browsable API.

## 🎯 Project Objective

The main objective of this project is to simplify hospital management operations through RESTful APIs, improve data management, and provide an
