# Customer Management System

A Python-based customer management application developed as part of a 7-day Python-to-Cloud learning sprint.

The project progressively evolves from a command-line CRUD application into a PostgreSQL-backed Django REST API with JWT authentication and automated CI testing.

## Project Overview

The project is developed across multiple stages:

- **Day 1:** Python fundamentals, customer CRUD operations, JSON persistence and Git.
- **Day 2:** PostgreSQL integration, SQL operations and database persistence.
- **Day 3:** Django REST Framework, JWT authentication, role-based permissions and GitHub Actions.

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Django 6.1.4
- **REST API:** Django REST Framework 3.18.3
- **Authentication:** JWT (Simple JWT)
- **Database:** PostgreSQL 18
- **Database Driver:** Psycopg 3
- **Environment Management:** python-dotenv
- **Version Control:** Git and GitHub
- **CI/CD:** GitHub Actions
- **Code Editor:** Visual Studio Code

## Features

### Day 1 – Python Customer Management

- Create customer records.
- Retrieve customers by ID.
- List all customers.
- Update customer details.
- Delete customers.
- JSON-based data persistence.
- Input validation and duplicate email prevention.

### Day 2 – PostgreSQL Integration

- Connected the application to PostgreSQL.
- Created the `studenthub` database.
- Implemented a customer table with primary key and unique email constraints.
- Used parameterized SQL queries.
- Tested database persistence and CRUD operations.

### Day 3 – Django REST API and JWT Authentication

Implemented the following endpoints:

| Method | Endpoint                   | Description          |
| ------ | -------------------------- | -------------------- |
| POST   | `/api/auth/token/`         | Obtain JWT tokens    |
| POST   | `/api/auth/token/refresh/` | Refresh access token |
| GET    | `/api/customers/`          | List customers       |
| POST   | `/api/customers/`          | Create customer      |
| GET    | `/api/customers/{id}/`     | Retrieve customer    |
| PATCH  | `/api/customers/{id}/`     | Update customer      |
| DELETE | `/api/customers/{id}/`     | Delete customer      |

### Authentication and Permissions

- JWT authentication is required for customer endpoints.
- Authenticated users can view customer records.
- Staff and administrators can create, update and delete customer records.
- Unauthenticated requests are rejected.
- Unauthorized operations return HTTP 403.

### Input Validation

- Customer name cannot be blank.
- Email must have a valid format.
- Email addresses must be unique.
- City is optional but cannot be blank when provided.
- Unknown customer IDs return HTTP 404.

## Installation and Setup

### Prerequisites

- Python
- PostgreSQL
- Git
- Visual Studio Code

### 1. Clone the repository

```bash
git clone https://github.com/atulgorthy07/customer-management.git
cd customer-management
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DB_NAME=studenthub
DB_USER=studenthub_app
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

Never commit `.env` or expose database credentials.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the Django development server

```bash
python manage.py runserver
```

API base URL:

```text
http://127.0.0.1:8000/
```

Django admin:

```text
http://127.0.0.1:8000/admin/
```

## Running Automated Tests

Run Django system checks:

```bash
python manage.py check
```

Run customer API tests:

```bash
python manage.py test customers
```

**Day 3 test result:** 8 automated tests passed locally and the GitHub Actions workflow completed successfully.

## Continuous Integration

GitHub Actions automatically runs the Django checks and customer API tests when code is pushed to the `main` branch or a pull request is opened.

Workflow file:

```text
.github/workflows/django-tests.yml
```

## Project Structure

```text
customer-management/
│
├── .github/
│   └── workflows/
│       └── django-tests.yml
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── customers/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── app.py
├── db_test.py
├── schema.sql
├── manage.py
├── requirements.txt
├── customers.json
├── README.md
└── .gitignore
```

## Future Development

- **Day 4:** AWS EC2, EBS and automated deployment.
- **Day 5:** Managed PostgreSQL using Amazon RDS.
- **Day 6:** AWS Lambda, API Gateway and serverless CI/CD.
- **Day 7:** Observability, architecture review and final demonstration.

## Repository

GitHub: https://github.com/atulgorthy07/customer-management
