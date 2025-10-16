# User Management API with TODO Functionality

A comprehensive FastAPI-based backend application featuring user management, authentication, and TODO functionality with production-ready features.

## 🚀 Features

### Core Features
- **User Management**: Complete CRUD operations for user accounts
- **Authentication & Authorization**: JWT-based authentication with role-based access control (RBAC)
- **TODO Management**: Create, read, update, and delete TODO items
- **Role-Based Access**: Admin, User, and Moderator roles with fine-grained permissions
- **Soft Deletes**: Important data is never permanently deleted

### Technical Features
- **FastAPI Framework**: Modern, fast (high-performance) web framework
- **Async/Await**: Full async support for better performance
- **PostgreSQL**: Robust relational database with async support
- **Redis**: Caching layer for improved performance
- **SQLAlchemy ORM**: Modern Python SQL toolkit and ORM
- **Alembic**: Database migration management
- **Pydantic**: Data validation using Python type annotations
- **JWT Tokens**: Secure authentication with access and refresh tokens
- **OpenAPI/Swagger**: Automatic interactive API documentation
- **Docker**: Containerized deployment with Docker Compose
- **Comprehensive Testing**: Unit and integration tests with pytest

## 📋 Requirements

- Python 3.11+
- PostgreSQL 12+
- Redis 6+
- Docker & Docker Compose (optional)

## 🛠️ Installation

### Local Development Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd <project-directory>
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Set up database**
```bash
# Create PostgreSQL database
createdb userdb

# Run migrations
alembic upgrade head
```

6. **Run the application**
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Docker Setup

1. **Create environment file**
```bash
cp .env.example .env
# Edit .env with your configuration
```

2. **Start all services**
```bash
docker-compose up -d
```

3. **Check logs**
```bash
docker-compose logs -f api
```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

Once the application is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## 🔑 API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get tokens
- `POST /api/v1/auth/refresh` - Refresh access token

### Users
- `GET /api/v1/users` - List all users (Admin only)
- `GET /api/v1/users/{user_id}` - Get user by ID
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user (Admin only)
- `GET /api/v1/users/search?q=query` - Search users (Admin only)

### Profile
- `GET /api/v1/profile` - Get current user profile
- `PUT /api/v1/profile` - Update current user profile

### Todos
- `POST /api/v1/todos` - Create a new TODO
- `GET /api/v1/todos` - List user's TODOs
- `GET /api/v1/todos/{todo_id}` - Get TODO by ID
- `PUT /api/v1/todos/{todo_id}` - Update TODO
- `DELETE /api/v1/todos/{todo_id}` - Delete TODO

### Health
- `GET /api/v1/health` - Health check
- `GET /api/v1/health/db` - Database health check

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication. After registering or logging in, you'll receive:

- `access_token`: Short-lived token for API requests (30 minutes)
- `refresh_token`: Long-lived token to get new access tokens (7 days)

### Using Authentication

Include the access token in the Authorization header:

```bash
Authorization: Bearer <access_token>
```

### Example Workflow

1. **Register a new user**
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "name": "John Doe",
    "password": "SecurePass123!"
  }'
```

2. **Login**
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePass123!"
  }'
```

3. **Create a TODO**
```bash
curl -X POST "http://localhost:8000/api/v1/todos" \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete project",
    "description": "Finish the FastAPI project",
    "status": "pending"
  }'
```

## 🧪 Testing

### Run all tests
```bash
pytest
```

### Run with coverage
```bash
pytest --cov=app --cov-report=html
```

### Run specific test file
```bash
pytest tests/test_auth.py
```

### Run specific test
```bash
pytest tests/test_auth.py::TestAuth::test_register_user
```

## 🗄️ Database Migrations

### Create a new migration
```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply migrations
```bash
alembic upgrade head
```

### Rollback migration
```bash
alembic downgrade -1
```

### Check current revision
```bash
alembic current
```

## 📁 Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py                 # Application entry point
│   ├── api/
│   │   ├── deps.py            # Shared dependencies
│   │   └── routes/
│   │       └── v1/            # API version 1
│   │           ├── auth.py    # Authentication routes
│   │           ├── users.py   # User management routes
│   │           ├── profile.py # Profile routes
│   │           ├── todos.py   # TODO routes
│   │           └── health.py  # Health check routes
│   ├── core/
│   │   ├── config.py          # Configuration
│   │   └── security.py        # Security utilities
│   ├── db/
│   │   ├── base.py            # Database base
│   │   ├── session.py         # Database session
│   │   └── models/            # SQLAlchemy models
│   ├── schemas/               # Pydantic schemas
│   ├── services/              # Business logic
│   └── repositories/          # Database operations
├── tests/                     # Test files
├── alembic/                   # Database migrations
├── docker-compose.yml         # Docker Compose configuration
├── Dockerfile                 # Docker configuration
├── requirements.txt           # Python dependencies
├── .env.example              # Example environment variables
└── README.md                 # This file
```

## 🔧 Configuration

### Environment Variables

Key environment variables (see `.env.example` for complete list):

- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `SECRET_KEY`: Secret key for JWT encoding (change in production!)
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Access token expiration (default: 30)
- `ALLOWED_ORIGINS`: CORS allowed origins (comma-separated)

### Security Considerations

1. **Change the SECRET_KEY** in production to a strong, random value
2. **Use HTTPS** in production
3. **Set up proper CORS** origins
4. **Configure rate limiting** if needed
5. **Use strong passwords** (enforced by validation)
6. **Regularly update dependencies**
7. **Review security headers** in production

## 🚢 Deployment

### Using Docker Compose (Recommended)

1. Set up environment variables
2. Run `docker-compose up -d`
3. The API will be available on port 8000

### Manual Deployment

1. Set up PostgreSQL and Redis
2. Configure environment variables
3. Run database migrations
4. Start the application with a production ASGI server:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Production Checklist

- [ ] Set `ENV=production` in environment
- [ ] Set `DEBUG=False`
- [ ] Use strong `SECRET_KEY`
- [ ] Configure HTTPS/SSL
- [ ] Set up proper CORS origins
- [ ] Configure database connection pooling
- [ ] Set up monitoring and logging
- [ ] Configure backups for PostgreSQL
- [ ] Set up Redis persistence
- [ ] Review security headers
- [ ] Configure rate limiting
- [ ] Set up health checks
- [ ] Configure auto-scaling if needed

## 📊 Database Schema

### Users Table
- `id`: UUID (Primary Key)
- `email`: String (Unique, Indexed)
- `name`: String
- `password_hash`: String
- `role`: Enum (admin, user, moderator)
- `is_active`: Boolean
- `email_verified`: Boolean
- `created_at`: DateTime
- `updated_at`: DateTime
- `last_login`: DateTime

### Todos Table
- `id`: UUID (Primary Key)
- `title`: String
- `description`: Text
- `status`: Enum (pending, in_progress, completed, cancelled)
- `completed`: Boolean
- `user_id`: String (Foreign Key → users.id)
- `is_active`: Boolean
- `created_at`: DateTime
- `updated_at`: DateTime

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add/update tests
5. Run tests and linting
6. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

For issues and questions:
- Check the [API documentation](http://localhost:8000/docs)
- Review existing issues
- Create a new issue with detailed information

## 🙏 Acknowledgments

- FastAPI for the excellent framework
- SQLAlchemy for the ORM
- Pydantic for data validation
- All contributors and users

---

**Made with ❤️ using FastAPI**
