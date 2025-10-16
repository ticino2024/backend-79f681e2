# Architecture Documentation

## System Architecture

### Overview

The application follows a layered architecture pattern with clear separation of concerns:

```
┌─────────────────────────────────────────┐
│         API Layer (FastAPI)             │
│  - Routes/Endpoints                     │
│  - Request/Response handling            │
│  - Authentication/Authorization         │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│         Service Layer                   │
│  - Business Logic                       │
│  - Data Validation                      │
│  - Transaction Management               │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│      Repository Layer                   │
│  - Database Operations (CRUD)           │
│  - Query Building                       │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│         Data Layer                      │
│  - SQLAlchemy Models                    │
│  - Database Schema                      │
└─────────────────────────────────────────┘
```

## Layer Responsibilities

### 1. API Layer (`app/api/`)

**Purpose**: Handle HTTP requests and responses

**Components**:
- `routes/v1/*.py`: API endpoint definitions
- `deps.py`: Shared dependencies (authentication, authorization)

**Responsibilities**:
- Request validation (via Pydantic schemas)
- Response formatting
- Authentication/Authorization
- HTTP status code management
- API documentation

### 2. Service Layer (`app/services/`)

**Purpose**: Implement business logic

**Components**:
- `user_service.py`: User management logic
- `auth_service.py`: Authentication logic
- `todo_service.py`: TODO management logic

**Responsibilities**:
- Business rule enforcement
- Complex data transformations
- Cross-entity operations
- Transaction coordination
- Error handling

### 3. Repository Layer (`app/repositories/`)

**Purpose**: Abstract database operations

**Components**:
- `user_repository.py`: User data access
- `todo_repository.py`: TODO data access

**Responsibilities**:
- CRUD operations
- Query building
- Data retrieval
- No business logic
- Return model instances

### 4. Data Layer (`app/db/`)

**Purpose**: Define data models and schema

**Components**:
- `models/`: SQLAlchemy ORM models
- `base.py`: Base model class
- `session.py`: Database session management

**Responsibilities**:
- Schema definition
- Relationships
- Constraints
- Database connection

## Design Patterns

### 1. Repository Pattern

Each entity has a dedicated repository that encapsulates data access logic:

```python
class UserRepository:
    async def create(self, user_data: dict) -> User
    async def get_by_id(self, user_id: str) -> Optional[User]
    async def update(self, user_id: str, data: dict) -> Optional[User]
    async def delete(self, user_id: str) -> bool
```

**Benefits**:
- Separation of concerns
- Testability
- Flexibility to change data sources
- Consistent data access patterns

### 2. Service Pattern

Business logic is centralized in service classes:

```python
class UserService:
    def __init__(self, session: AsyncSession):
        self.repository = UserRepository(session)
    
    async def create_user(self, user_data: UserCreate) -> User:
        # Business logic here
        # Validation
        # Authorization checks
        return await self.repository.create(...)
```

**Benefits**:
- Business logic reusability
- Transaction management
- Clear business rules
- Easy to test

### 3. Dependency Injection

FastAPI's dependency injection is used throughout:

```python
async def get_current_user(
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
) -> User:
    # Dependency resolution
```

**Benefits**:
- Loose coupling
- Easy testing (mock dependencies)
- Clean code
- Automatic resource management

### 4. Soft Delete Pattern

Important data is never permanently deleted:

```python
class BaseModel:
    is_active: bool = True
    
# Soft delete
async def delete(self, user_id: str) -> bool:
    await self.session.execute(
        update(User)
        .where(User.id == user_id)
        .values(is_active=False)
    )
```

**Benefits**:
- Data recovery
- Audit trail
- Compliance
- Safety

## Security Architecture

### Authentication Flow

```
1. User registers → Password hashed with bcrypt
2. User logs in → Credentials validated
3. Server creates JWT tokens (access + refresh)
4. Client stores tokens
5. Client sends access token with requests
6. Server validates token on each request
7. Token expires → Client uses refresh token
8. Server issues new tokens
```

### Authorization

Role-Based Access Control (RBAC):

```python
# Role hierarchy
ADMIN > MODERATOR > USER

# Permission checks
@router.get("/admin/users")
async def list_users(
    current_user = Depends(require_admin)
):
    # Only accessible to admins
```

### Security Measures

1. **Password Security**
   - Bcrypt hashing
   - Strong password requirements
   - No password in responses

2. **Token Security**
   - JWT with expiration
   - Separate access and refresh tokens
   - Token validation on each request

3. **Input Validation**
   - Pydantic models
   - Type checking
   - SQL injection prevention (SQLAlchemy)

4. **Security Headers**
   - X-Content-Type-Options
   - X-Frame-Options
   - X-XSS-Protection
   - HSTS (in production)

## Database Design

### Entity Relationship Diagram

```
┌─────────────┐
│    User     │
├─────────────┤
│ id (PK)     │
│ email       │◄──────────┐
│ name        │           │
│ role        │           │
│ ...         │           │
└─────────────┘           │
                          │ 1:N
                          │
                    ┌─────┴──────┐
                    │    Todo    │
                    ├────────────┤
                    │ id (PK)    │
                    │ user_id(FK)│
                    │ title      │
                    │ status     │
                    │ ...        │
                    └────────────┘
```

### Indexing Strategy

- Primary keys: UUID (indexed by default)
- Foreign keys: Indexed for joins
- Email: Unique index for fast lookups
- Timestamps: For ordering and filtering

## API Design Principles

### 1. RESTful Conventions

- Use HTTP methods correctly (GET, POST, PUT, DELETE)
- Resource-based URLs
- Consistent naming
- Proper status codes

### 2. Versioning

- URL-based versioning (`/api/v1/`)
- Easy to introduce breaking changes
- Backwards compatibility

### 3. Pagination

```python
# Query parameters
?page=1&size=10

# Response format
{
    "data": [...],
    "total": 100,
    "page": 1,
    "size": 10,
    "pages": 10
}
```

### 4. Error Handling

Consistent error responses:

```json
{
    "detail": "User not found",
    "error_code": "USER_NOT_FOUND"
}
```

## Testing Strategy

### Test Pyramid

```
      ┌──────────┐
      │   E2E    │  (Few, expensive)
      ├──────────┤
      │Integration│ (Some, moderate)
      ├──────────┤
      │   Unit    │ (Many, fast)
      └──────────┘
```

### Test Organization

- `tests/test_*.py`: Test files
- `tests/conftest.py`: Shared fixtures
- Unit tests: Test individual functions
- Integration tests: Test API endpoints

### Test Database

- SQLite for tests (in-memory or file)
- Separate from production database
- Clean state for each test

## Performance Considerations

### 1. Async/Await

All I/O operations are async:
- Database queries
- HTTP requests
- File operations

### 2. Connection Pooling

- Database connection pool
- Redis connection pool
- Reuse connections

### 3. Caching Strategy

- Redis for caching
- Cache frequently accessed data
- Invalidate on updates

### 4. Query Optimization

- Use indexes
- Avoid N+1 queries
- Eager loading for relationships
- Pagination for large datasets

## Deployment Architecture

### Docker Compose Setup

```
┌─────────────┐
│   Nginx     │ (Optional reverse proxy)
└──────┬──────┘
       │
┌──────▼──────┐
│  FastAPI    │ (Application)
└──────┬──────┘
       │
       ├──────┬──────────┐
       │      │          │
┌──────▼───┐ ┌▼───────┐ ┌▼──────┐
│PostgreSQL│ │ Redis  │ │ Other │
└──────────┘ └────────┘ └───────┘
```

### Scaling Considerations

1. **Horizontal Scaling**
   - Multiple API instances
   - Load balancer
   - Stateless design

2. **Database Scaling**
   - Read replicas
   - Connection pooling
   - Query optimization

3. **Caching**
   - Redis cluster
   - Cache hit rate monitoring

## Monitoring & Logging

### Application Logs

- Request/response logging
- Error logging
- Security event logging

### Health Checks

- `/api/v1/health`: Application health
- `/api/v1/health/db`: Database connectivity

### Metrics (Future)

- Request rate
- Response time
- Error rate
- Database query time

## Future Enhancements

1. **Features**
   - Email verification
   - Password reset via email
   - User avatar upload
   - TODO attachments

2. **Technical**
   - GraphQL support
   - WebSocket support
   - Background tasks (Celery)
   - Full-text search

3. **Observability**
   - Prometheus metrics
   - Distributed tracing
   - APM integration
   - Log aggregation

4. **Security**
   - OAuth2 integration
   - 2FA support
   - Rate limiting per user
   - IP whitelist/blacklist
