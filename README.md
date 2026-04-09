# Healthcare Backend API

A RESTful backend system for managing patients, doctors, and their assignments — built with **Django**, **Django REST Framework**, **PostgreSQL**, and **JWT Authentication**.

---

## Tech Stack

- **Backend:** Django 4.2, Django REST Framework
- **Database:** PostgreSQL
- **Authentication:** JWT via `djangorestframework-simplejwt`
- **Environment Config:** `python-dotenv`

---

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Abdulla-1234/healthcare-backend.git
cd healthcare-backend
```

### 2. Create & Activate Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
cp .env.example .env
```
Open `.env` and fill in your values:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=healthcare_db
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
```

### 5. Create PostgreSQL Database
```sql
psql -U postgres
CREATE DATABASE healthcare_db;
\q
```

### 6. Run Migrations
```bash
python manage.py migrate
```

### 7. Start the Server
```bash
python manage.py runserver
```

API is now live at: **http://127.0.0.1:8000**

---

## Project Structure

```
healthcare_backend/
├── healthcare_backend/     # Project settings & root URLs
│   ├── settings.py
│   └── urls.py
├── authentication/         # Register & Login (JWT)
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── patients/               # Patient CRUD
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── doctors/                # Doctor CRUD
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── mappings/               # Patient-Doctor Assignment
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── requirements.txt
├── .env.example
└── manage.py
```

---

## Authentication

All endpoints except **Register** and **Login** require a JWT token.

Add this header to every request:
```
Authorization: Bearer <your_access_token>
```

---

## API Endpoints

### Auth

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/api/auth/register/` | ❌ | Register a new user |
| POST | `/api/auth/login/` | ❌ | Login and receive JWT tokens |

#### Register
```json
POST /api/auth/register/
{
  "name": "abdulla",
  "email": "abdulla@example.com",
  "password": "SecurePass123!"
}
```

#### Login
```json
POST /api/auth/login/
{
  "email": "abdulla@example.com",
  "password": "SecurePass123!"
}
```
**Response:**
```json
{
  "message": "Login successful.",
  "user": { "id": 1, "name": "abdulla", "email": "abdulla@example.com" },
  "tokens": {
    "access": "eyJ...",
    "refresh": "eyJ..."
  }
}
```

---

### Patients

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/patients/` | Add a new patient |
| GET | `/api/patients/` | List all your patients |
| GET | `/api/patients/<id>/` | Get a specific patient |
| PUT | `/api/patients/<id>/` | Update patient details |
| DELETE | `/api/patients/<id>/` | Delete a patient |

#### Patient Payload
```json
{
  "name": "Abdulla",
  "age": 23,
  "gender": "M",
  "contact_number": "9110418102",
  "address": "123 Main St, City",
  "medical_history": "eyesight, long"
}
```
> Gender options: `"M"` (Male), `"F"` (Female), `"O"` (Other)

---

### Doctors

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/doctors/` | Add a new doctor |
| GET | `/api/doctors/` | List all doctors |
| GET | `/api/doctors/<id>/` | Get a specific doctor |
| PUT | `/api/doctors/<id>/` | Update doctor details |
| DELETE | `/api/doctors/<id>/` | Delete a doctor |

#### Doctor Payload
```json
{
  "name": "Rajesh Kumar",
  "specialization": "Cardiologist",
  "email": "rajesh@hospital.com",
  "contact_number": "9123456789",
  "experience_years": 12,
  "available": true
}
```

---

### Patient-Doctor Mappings

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/mappings/` | Assign a doctor to a patient |
| GET | `/api/mappings/` | List all mappings |
| GET | `/api/mappings/<patient_id>/` | Get all doctors for a patient |
| DELETE | `/api/mappings/delete/<id>/` | Remove a doctor from a patient |

#### Mapping Payload
```json
{
  "patient": 1,
  "doctor": 2,
  "notes": "Follow-up cardiac review"
}
```

---

## 🧪 Testing with Postman

1. Import the base URL: `http://127.0.0.1:8000`
2. Call `POST /api/auth/register/` to create a user
3. Call `POST /api/auth/login/` and copy the `access` token
4. In Postman → **Authorization** tab → Type: **Bearer Token** → paste token
5. Test all other endpoints

---

## 🔒 Security Notes

- `.env` is excluded from the repository via `.gitignore`
- Copy `.env.example` to `.env` and fill in your own credentials
- Never commit real credentials to GitHub
- JWT access tokens expire after **24 hours**; use the refresh token to get a new one

---

## ✅ Requirements Checklist

- [x] Django + Django REST Framework
- [x] PostgreSQL database
- [x] JWT Authentication (`djangorestframework-simplejwt`)
- [x] RESTful APIs for Patients, Doctors, and Mappings
- [x] Django ORM for all database operations
- [x] Input validation and error handling
- [x] Environment variables for sensitive config
- [x] Authenticated-only access to protected endpoints
