# NeoSapients Backend API

A well-architected, multi-tenant AI agent platform backend service built with FastAPI, PostgreSQL, and Redis. Implements enterprise-grade security patterns, scalability principles, and maintainability best practices.

## 🏗️ Architecture Overview

### Core Technologies
- **FastAPI** - High-performance async API framework with automatic OpenAPI documentation
- **PostgreSQL** - Robust relational database with multi-tenant schema isolation
- **Redis** - High-performance caching and session management
- **SQLAlchemy** - Type-safe database ORM with connection pooling
- **Pydantic** - Data validation and serialization
- **JWT** - Secure authentication with RS256/HS256 support and token revocation

### Security Features
- **Multi-tenant isolation** - Database schema separation per tenant
- **JWT authentication** - RS256 asymmetric encryption with refresh tokens
- **Rate limiting** - Redis-backed request throttling
- **SQL injection prevention** - Parameterized queries and tenant validation
- **CORS protection** - Configurable cross-origin resource sharing
- **Token revocation** - Redis-backed token blocklist
- **Role-based access control** - Granular permission system



## 🚀 Quick Start

### Prerequisites
- **Docker & Docker Compose** - For database and services
- **Python 3.9+** - For the backend API
- **Make** - For development commands

### Development Setup
```bash
# Clone and setup
git clone <repository-url>
cd neosapients-backend

# Start database and Redis
make db-start

# Start backend with auto-reload
make dev
```

### Staging/Pre-Production Setup
```bash
# Start all services
make full-start

# With nginx reverse proxy
docker-compose --profile nginx up -d nginx
```



## 📋 Development Commands

### Core Commands
```bash
make dev            # Start backend with auto-reload
make start          # Start backend server
make stop           # Stop backend server
make restart        # Restart backend server
make logs           # View server logs
```

### Database Management
```bash
make db-start       # Start PostgreSQL and Redis
make db-stop        # Stop database services
make db-reset       # Reset database (⚠️ destructive)
make db-logs        # View database logs
```

### Full Stack
```bash
make full-start     # Start all services
make full-stop      # Stop all services
make full-restart   # Restart all services
```

### Health & Testing
```bash
make health         # Check API health
make test-api       # Run API tests
make status         # Show service status
```

## 🌐 API Access

### Development
- **API Documentation**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health
- **API Base**: http://localhost:8000/api/v1/

### Staging/Pre-Production (with nginx)
- **API Documentation**: http://localhost.neosapients.ai/docs
- **ReDoc Documentation**: http://localhost.neosapients.ai/redoc
- **Health Check**: http://localhost.neosapients.ai/health
- **API Base**: http://localhost.neosapients.ai/api/v1/

## 🔐 Authentication & Security

### JWT Configuration
The API supports both HS256 (symmetric) and RS256 (asymmetric) JWT algorithms:

```bash
# For HS256 (development/staging)
JWT_SECRET_KEY=your-secret-key-here

# For RS256 (recommended for production)
RS256_PRIVATE_KEY_PATH=/path/to/private.pem
RS256_PUBLIC_KEY_PATH=/path/to/public.pem
```

### API Endpoints
- `POST /api/v1/auth/login` - User authentication
- `POST /api/v1/auth/refresh` - Token refresh
- `POST /api/v1/auth/logout` - Token revocation
- `GET /api/v1/auth/health/redis` - Redis health check
- `GET /api/v1/auth/metrics/revocation` - Token revocation metrics

### Rate Limiting
- **Login attempts**: 5 attempts per 5 minutes per IP/email
- **API requests**: 10 requests per second per IP
- **Redis-backed**: Persistent across server restarts

## 🏛️ Multi-Tenant Architecture

### Platform vs Tenant APIs
- **Platform APIs** (`/api/v1/platform/*`) - System-wide management
  - Employee management
  - Role and permission management
  - Agent templates and marketplace
  - Deployment pipelines
  - Integration templates

- **Tenant APIs** (`/api/v1/tenant/*`) - Tenant-specific operations
  - Tenant user management
  - Agent instances and deployments
  - Tenant-specific configurations
  - Data queries and analytics

### Database Schema Isolation
Each tenant gets a dedicated PostgreSQL schema (`tenant_<slug>`) ensuring complete data isolation and security.

## 📁 Project Structure

```
neosapients-backend/
├── app/                    # Application code
│   ├── api/               # API routes and endpoints
│   │   └── v1/           # API version 1
│   │       ├── endpoints/
│   │       │   ├── platform/    # Platform routers
│   │       │   └── tenant/      # Tenant routers
│   │       └── api.py           # Main API router
│   ├── core/             # Core functionality
│   │   ├── auth.py       # JWT authentication
│   │   ├── config.py     # Configuration management
│   │   ├── database.py   # Database connection
│   │   └── logging.py    # Structured logging
│   ├── models/           # SQLAlchemy models
│   ├── repositories/     # Data access layer
│   ├── schemas/          # Pydantic schemas
│   └── services/         # Business logic
├── init-scripts/         # Database initialization
├── DataModels/          # Data model documentation
├── Postman Collection/  # API testing collections
├── main.py             # FastAPI application entry
├── requirements.txt    # Python dependencies
├── docker-compose.yml  # Service orchestration
├── nginx.conf         # Reverse proxy configuration
├── Makefile           # Development commands
└── README.md          # This file
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the root directory:

```bash
# Database
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_USER=neosapients
POSTGRES_PASSWORD=secure_password
POSTGRES_DB=neosapients_platform

# Redis
REDIS_URL=redis://localhost:6379

# Security
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
JWT_ALGORITHM=HS256  # or RS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# Application
DEBUG=false
ALLOWED_HOSTS=localhost,localhost.neosapients.ai
```

### Nginx Configuration
The included `nginx.conf` provides:
- **Reverse proxy** to backend API
- **SSL/TLS termination** with automatic certificate generation
- **Rate limiting** and security headers
- **Gzip compression** for performance
- **Health check endpoints**

## 🧪 Testing & Quality

### API Testing
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test authentication
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin@neosapients.ai","password":"password"}'
```

### Postman Collections
- **Platform Core API** - Platform management endpoints
- **Tenant API** - Tenant-specific operations
- **Environment** - Pre-configured variables and authentication

### Code Quality & Best Practices
- **Type hints** throughout the codebase for better maintainability
- **Pydantic validation** for all API inputs/outputs ensuring data integrity
- **SQLAlchemy** for type-safe database operations with connection pooling
- **Structured logging** with request IDs for observability
- **Error handling** with proper HTTP status codes and meaningful error messages
- **Repository pattern** for clean separation of data access logic
- **Service layer** for business logic encapsulation
- **Comprehensive API documentation** with OpenAPI/Swagger

## 🚀 Deployment

### Docker Deployment
```bash
# Build and start all services
docker-compose up -d

# With nginx reverse proxy
docker-compose --profile nginx up -d
```

### Pre-Production Considerations
- **Environment variables** for all sensitive configuration
- **SSL certificates** from trusted CA
- **Database backups** and monitoring
- **Log aggregation** and monitoring
- **Health checks** and auto-scaling
- **Security headers** and CORS configuration



## 🔍 Monitoring & Observability

### Health Checks
- **API Health**: `GET /health`
- **Redis Health**: `GET /api/v1/auth/health/redis`
- **Database Health**: Built into API health check

### Metrics
- **Token Revocation**: `GET /api/v1/auth/metrics/revocation`
- **Rate Limiting**: Redis-based tracking
- **Request Logging**: Structured JSON logs

### Logging
- **Structured JSON** format for easy parsing
- **Request IDs** for request tracing
- **Log levels** configurable per environment
- **Error tracking** with stack traces

## 🤝 Contributing

### Development Workflow
1. **Fork** the repository
2. **Create** a feature branch
3. **Implement** changes with tests
4. **Submit** a pull request

### Code Standards
- **Type hints** required for all functions
- **Docstrings** for public APIs
- **Pydantic models** for data validation
- **Repository pattern** for data access
- **Service layer** for business logic

## 📚 Documentation

- **API Documentation**: Available at `/docs` (Swagger UI)
- **ReDoc**: Available at `/redoc` (alternative documentation)
- **Postman Collections**: See `Postman Collection/` directory

## 🔒 Security

This codebase implements enterprise-grade security practices and follows security best practices:
- **Input validation** with Pydantic
- **SQL injection prevention** with parameterized queries
- **JWT token security** with proper expiration and revocation
- **Multi-tenant isolation** at the database level
- **Rate limiting** to prevent abuse
- **CORS protection** for cross-origin requests
- **Security headers** for XSS and other attacks



## 📄 License

[Add your license information here]

---

## ⚠️ Production Deployment Notice

**This codebase is designed for development, testing, and staging environments.** While it implements enterprise-grade security patterns, scalability principles, and maintainability best practices, it has not undergone comprehensive security testing, penetration testing, or production hardening.

### Production Readiness Checklist
Before deploying to production, ensure:
- [ ] **Security audit** completed by security team
- [ ] **Penetration testing** performed
- [ ] **Load testing** under expected traffic
- [ ] **Monitoring and alerting** configured
- [ ] **Backup and disaster recovery** procedures tested
- [ ] **Compliance requirements** met (GDPR, SOC2, etc.)
- [ ] **Operational runbooks** documented
- [ ] **Incident response** procedures established

This well-architected codebase provides a solid foundation but requires additional security measures, operational controls, and comprehensive testing before production deployment.
