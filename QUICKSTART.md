# Quick Start Guide

Get your FastAPI User Management API running in 5 minutes!

## 🚀 Option 1: Docker (Recommended for beginners)

The fastest way to get started:

### Step 1: Prerequisites
- Install [Docker](https://docs.docker.com/get-docker/)
- Install [Docker Compose](https://docs.docker.com/compose/install/)

### Step 2: Start the application

```bash
# Clone the repository (if not already done)
git clone <repository-url>
cd <project-directory>

# Start all services (API, PostgreSQL, Redis)
docker-compose up -d

# Check if services are running
docker-compose ps

# View logs
docker-compose logs -f api
```

### Step 3: Access the application

- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Step 4: Test the API

Open your browser and go to http://localhost:8000/docs

Or use curl:

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Register a user
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "name": "John Doe",
    "password": "SecurePass123!"
  }'
```

### Step 5: Stop the application

```bash
docker-compose down
```

---

## 🛠️ Option 2: Local Development

### Step 1: Prerequisites
- Python 3.11+
- PostgreSQL 12+ or SQLite (for development)
- Redis 6+ (optional for development)

### Step 2: Setup

```bash
# Clone the repository
git clone <repository-url>
cd <project-directory>

# Run setup script (Linux/Mac)
chmod +x scripts/setup.sh
./scripts/setup.sh

# Or manually:
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Configure environment

The `.env` file has been created with SQLite (for quick start):

```bash
# Using SQLite (default in .env)
DATABASE_URL=sqlite+aiosqlite:///./app.db

# Or use PostgreSQL (recommended for production)
# DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/userdb
```

### Step 4: Initialize database

```bash
# Run migrations
alembic upgrade head

# (Optional) Create admin user
python scripts/create_admin.py
```

### Step 5: Start the application

```bash
# Development mode (with auto-reload)
uvicorn app.main:app --reload

# Or using make
make run
```

### Step 6: Access the application

- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 📝 First Steps

### 1. Register a User

Go to http://localhost:8000/docs and try the `/api/v1/auth/register` endpoint:

```json
{
  "email": "user@example.com",
  "name": "John Doe",
  "password": "SecurePass123!"
}
```

**Password Requirements:**
- At least 8 characters
- One uppercase letter
- One lowercase letter
- One digit
- One special character

### 2. Login

Use `/api/v1/auth/login` with your credentials:

```json
{
  "email": "user@example.com",
  "password": "SecurePass123!"
}
```

You'll receive:
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer"
}
```

### 3. Authorize in Swagger

1. Copy the `access_token`
2. Click the "Authorize" button at the top of the Swagger page
3. Enter: `Bearer <access_token>`
4. Click "Authorize"

Now you can access protected endpoints!

### 4. Create a TODO

Use `/api/v1/todos` (POST):

```json
{
  "title": "My first TODO",
  "description": "Complete the FastAPI tutorial",
  "status": "pending"
}
```

### 5. List Your TODOs

Use `/api/v1/todos` (GET) to see all your TODOs.

---

## 🎯 What's Next?

### Explore the API

- **Profile Management**: `/api/v1/profile`
- **User Management**: `/api/v1/users` (admin only)
- **TODO Management**: `/api/v1/todos`

### Admin Features

Create an admin user to access admin features:

```bash
python scripts/create_admin.py
```

Login with:
- Email: `admin@example.com`
- Password: `AdminPass123!`

Admin can:
- List all users
- Search users
- Delete users
- View all todos

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test
pytest tests/test_auth.py
```

### Customize

1. **Change SECRET_KEY**: Edit `.env` file
2. **Configure Database**: Switch to PostgreSQL in `.env`
3. **Enable Redis**: Configure Redis URL
4. **CORS Settings**: Update `ALLOWED_ORIGINS`

---

## 🐛 Troubleshooting

### Port Already in Use

If port 8000 is already in use:

```bash
# Use a different port
uvicorn app.main:app --reload --port 8001
```

### Database Connection Issues

**SQLite (default):**
- Automatically creates `app.db` file
- No setup needed

**PostgreSQL:**
1. Make sure PostgreSQL is running
2. Create database: `createdb userdb`
3. Update `DATABASE_URL` in `.env`
4. Run migrations: `alembic upgrade head`

### Module Not Found

Make sure virtual environment is activated:

```bash
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### Migration Issues

Reset database:

```bash
# Delete database
rm app.db  # For SQLite

# Run migrations again
alembic upgrade head
```

---

## 📚 Learn More

- **Full Documentation**: See [README.md](README.md)
- **Architecture**: See [ARCHITECTURE.md](ARCHITECTURE.md)
- **Contributing**: See [CONTRIBUTING.md](CONTRIBUTING.md)
- **API Docs**: http://localhost:8000/docs

---

## 🆘 Need Help?

- Check the [README.md](README.md) for detailed documentation
- Look at existing issues on GitHub
- Open a new issue with your question

---

**Happy Coding! 🎉**
