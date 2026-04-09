# Healthcare Backend API

A Django REST Framework backend for managing patients, doctors, and their assignments. Secured with JWT authentication and backed by PostgreSQL.

---

## Setup Instructions

### 1. Clone & Install
```bash
git clone <repo-url>
cd healthcare_backend
pip install -r requirements.txt
```

### 2. Configure Environment
Copy `.env` and fill in your values:
```
SECRET_KEY=your-long-random-secret-key
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
```

### 3. Create PostgreSQL Database
```sql
CREATE DATABASE healthcare_db;
```

### 4. Migrate & Run
```bash
python manage.py migrate
python manage.py runserver
```

---

## API Reference

### Authentication

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/register/` | ❌ | Register a new user |
| POST | `/api/auth/login/` | ❌ | Login and get JWT tokens |

#### Register
```json
POST /api/auth/register/
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "SecurePass123!"
}
```

#### Login
```json
POST /api/auth/login/
{
  "email": "john@example.com",
  "password": "SecurePass123!"
}
```
Returns: `{ "tokens": { "access": "...", "refresh": "..." } }`

Use the access token as: `Authorization: Bearer <access_token>`

---

### Patients

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/patients/` | Create a patient |
| GET | `/api/patients/` | List your patients |
| GET | `/api/patients/<id>/` | Get patient details |
| PUT | `/api/patients/<id>/` | Update a patient |
| DELETE | `/api/patients/<id>/` | Delete a patient |

#### Patient Fields
```json
{
  "name": "Jane Smith",
  "age": 35,
  "gender": "F",
  "contact_number": "+91-9876543210",
  "address": "123 Main St, City",
  "medical_history": "Diabetic, Hypertension"
}
```
Gender options: `"M"` (Male), `"F"` (Female), `"O"` (Other)

---

### Doctors

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/doctors/` | Add a doctor |
| GET | `/api/doctors/` | List all doctors |
| GET | `/api/doctors/<id>/` | Get doctor details |
| PUT | `/api/doctors/<id>/` | Update a doctor |
| DELETE | `/api/doctors/<id>/` | Delete a doctor |

#### Doctor Fields
```json
{
  "name": "Rajesh Kumar",
  "specialization": "Cardiologist",
  "email": "rajesh@hospital.com",
  "contact_number": "+91-9123456789",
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
| GET | `/api/mappings/<patient_id>/` | Get doctors for a patient |
| DELETE | `/api/mappings/delete/<id>/` | Remove a mapping |

#### Create Mapping
```json
POST /api/mappings/
{
  "patient": 1,
  "doctor": 2,
  "notes": "Follow-up appointment for cardiac review"
}
```

---

## Project Structure
```
healthcare_backend/
├── healthcare_backend/     # Project config
│   ├── settings.py
│   └── urls.py
├── authentication/         # Register & Login
│   ├── views.py
│   ├── serializers.py
│   └── urls.py
├── patients/               # Patient CRUD
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   └── urls.py
├── doctors/                # Doctor CRUD
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   └── urls.py
├── mappings/               # Patient-Doctor Assignment
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   └── urls.py
├── requirements.txt
└── .env
```

## Key Design Decisions
- **JWT Auth**: Access token (24h) + Refresh token (7d) via `djangorestframework-simplejwt`
- **Ownership**: Patients are scoped to the user who created them; doctors are globally visible
- **Mapping Guard**: Only the patient's owner can assign/remove doctors from that patient
- **Partial Updates**: `PUT` endpoints support partial updates (PATCH semantics)
- **Unique Constraint**: A doctor can only be assigned to a patient once
