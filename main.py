from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from contextlib import asynccontextmanager
import uvicorn
from typing import Dict, Any

from app.core.config import settings
from app.core.database import engine, Base
from app.api.v1.api import api_router
from app.core.logging import setup_logging

# Setup logging
logger = setup_logging()

# Security
security = HTTPBearer()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    logger.info("Starting NeoSapients API...")
    
    # Test database connection and dynamically discover all tables
    try:
        from app.core.database import check_db_connection, fetch_all_tables_from_database, get_all_table_row_counts
        from app.services.tenant_service import TenantService
        
        if check_db_connection():
            if settings.app.DEBUG:
                logger.info("Database connection successful - discovering database schema")
            
            # Dynamically discover all tables from PostgreSQL
            discovered_tables = fetch_all_tables_from_database()
            
            if discovered_tables.get('discovery_successful', False):
                logger.info("✅ Database schema discovery successful")
                
                # Get row counts for all discovered tables
                row_counts = get_all_table_row_counts(discovered_tables)
                total_rows = row_counts.get('grand_total', 0)
                
                if total_rows > 0:
                    logger.info(f"✅ Database contains {total_rows:,} total rows - ready to serve API requests")
                else:
                    logger.warning("⚠️  Database tables exist but appear to be empty")
                    
            else:
                if settings.app.DEBUG:
                    logger.warning("⚠️  Database schema discovery failed")
                    logger.info("API will start but database operations may not work correctly")

            # Load tenant mappings for safe schema usage
            try:
                from app.core.database import SessionLocal
                db = SessionLocal()
                try:
                    TenantService.load_tenants_from_database(db)
                finally:
                    db.close()
            except Exception as e:
                logger.error(f"Failed to load tenant mappings: {e}")
        else:
            logger.error("❌ Database connection failed - check if PostgreSQL is running")
            if settings.app.DEBUG:
                logger.error("API will start but database operations will fail")
            
    except Exception as e:
        logger.error(f"Failed to discover database schema: {e}")
        logger.error("API will start but database operations may fail")
    
    yield
    
    # Shutdown
    logger.info("Shutting down NeoSapients API...")

# Create FastAPI app
app = FastAPI(
    title="NeoSapients API",
    description="""
# NeoSapients Multi-Tenant AI Agent Platform API

A comprehensive API for managing a multi-tenant AI agent platform with platform-level administration and tenant-specific customization capabilities.

## 🚀 Quick Start

1. **Authentication**: Use the `/api/v1/auth/login` endpoint to get a JWT token
2. **Platform APIs**: Access platform-level resources (employees, roles, agents, etc.)
3. **Tenant APIs**: Access tenant-specific resources (users, customizations, etc.)

## 📚 API Categories

### 🔐 Authentication
- **POST** `/api/v1/auth/login` - Authenticate and get JWT token

### 🏥 System Health
- **GET** `/health` - Check API health status
- **GET** `/api/v1/database/discover` - Discover database schema

### 👥 Platform Management
- **Employees**: Platform staff management
- **Roles & Permissions**: Access control system
- **Tenants**: Multi-tenant organization management
- **Agents**: AI agent lifecycle management
- **Marketplace**: Agent marketplace operations

### 🏢 Tenant Operations
- **Users**: Tenant user management
- **Agent Instances**: Deployed agent management
- **Customizations**: Agent customization management
- **Integrations**: Tenant-specific integrations

## 🔑 Authentication

All API endpoints require authentication using JWT tokens. Include the token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## 📄 Response Format

All list endpoints return paginated responses:

```json
{
  "items": [...],
  "total": 100,
  "limit": 25,
  "offset": 0,
  "sort": {"by": null, "dir": null},
  "filters": {}
}
```

## 🛠️ Development

- **Swagger UI**: `/docs` - Interactive API documentation
- **ReDoc**: `/redoc` - Alternative API documentation
- **OpenAPI Schema**: `/openapi.json` - Raw OpenAPI specification

## 🔗 Related Documentation

- [Architecture Guide](/api/v1/docs/architecture) - System architecture and design
- [Database Schema](/api/v1/docs/database) - Database schema documentation
- [Postman Collections](/api/v1/docs/postman) - API testing collections
- [Project README](/api/v1/docs/readme) - Project overview and setup guide

---

**Version**: 1.0.0  
**Environment**: Development  
**Database**: PostgreSQL with multi-tenant schemas
""",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
    contact={
        "name": "NeoSapients API Support",
        "email": "support@neosapients.ai",
    },
    license_info={
        "name": "Proprietary",
        "url": "https://neosapients.ai/license",
    },
    servers=[
        {
            "url": "http://localhost:8000",
            "description": "Development server"
        },
        {
            "url": "https://api.neosapients.ai",
            "description": "Production server"
        }
    ],
    tags=[
        {
            "name": "authentication",
            "description": "Authentication and authorization endpoints"
        },
        {
            "name": "platform_core",
            "description": "Platform-level administration and management"
        },
        {
            "name": "tenant_acmecorp",
            "description": "Tenant-specific operations and data"
        },
        {
            "name": "query",
            "description": "Generic query endpoints for dynamic table access"
        },
        {
            "name": "public",
            "description": "Public endpoints accessible without authentication"
        }
    ]
)

# Add CORS middleware
allowed_hosts = [h.strip() for h in settings.app.ALLOWED_HOSTS.split(',')] if settings.app.ALLOWED_HOSTS else []
if not settings.app.DEBUG and (not allowed_hosts or allowed_hosts == ['*']):
    allowed_hosts = []  # default strict; require explicit hosts in prod

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_hosts if allowed_hosts else ["http://localhost"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(api_router, prefix="/api/v1")

@app.get("/", tags=["public"])
async def root() -> Dict[str, Any]:
    """
    **Root Endpoint**
    
    Welcome endpoint that provides basic API information.
    
    **Usage:**
    - No authentication required
    - Returns API version and status
    
    **Example Response:**
    ```json
    {
      "message": "Welcome to NeoSapients API",
      "version": "1.0.0",
      "status": "running"
    }
    ```
    """
    return {
        "message": "Welcome to NeoSapients API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health", tags=["public"])
async def health_check() -> Dict[str, Any]:
    """
    **Health Check Endpoint**
    
    Check the health status of the NeoSapients API service.
    
    **Usage:**
    - No authentication required
    - Used by load balancers and monitoring systems
    - Returns service status and version information
    
    **Example Response:**
    ```json
    {
      "status": "healthy",
      "service": "neosapients-api",
      "version": "1.0.0"
    }
    ```
    
    **Status Values:**
    - `healthy`: Service is running normally
    - `unhealthy`: Service has issues
    """
    return {
        "status": "healthy",
        "service": "neosapients-api",
        "version": "1.0.0"
    }





@app.get("/api/v1/database/discover", tags=["public"])
async def discover_database_schema() -> Dict[str, Any]:
    """
    **Database Schema Discovery**
    
    Dynamically discover all tables and schemas in the database.
    
    **Usage:**
    - No authentication required
    - Returns comprehensive database schema information
    - Useful for development and debugging
    
    **Example Response:**
    ```json
    {
      "status": "success",
      "message": "Database schema discovered successfully",
      "discovery": {
        "total_schemas": 2,
        "total_tables": 28,
        "schemas": {
          "platform_core": {
            "tables": ["employees", "roles", "permissions", ...],
            "table_count": 20
          },
          "tenant_acmecorp": {
            "tables": ["users", "roles", "permissions", ...],
            "table_count": 8
          }
        }
      },
      "row_counts": {
        "grand_total": 40,
        "platform_core": 25,
        "tenant_acmecorp": 15
      }
    }
    ```
    """
    try:
        from app.core.database import fetch_all_tables_from_database, get_all_table_row_counts
        
        # Discover all tables
        discovered_tables = fetch_all_tables_from_database()
        
        if discovered_tables.get('discovery_successful', False):
            # Get row counts for all tables
            row_counts = get_all_table_row_counts(discovered_tables)
            
            return {
                "status": "success",
                "message": "Database schema discovered successfully",
                "discovery": discovered_tables,
                "row_counts": row_counts,
                "summary": {
                    "total_schemas": discovered_tables.get('total_schemas', 0),
                    "total_tables": discovered_tables.get('total_tables', 0),
                    "total_rows": row_counts.get('grand_total', 0)
                }
            }
        else:
            return {
                "status": "error",
                "message": "Failed to discover database schema",
                "error": discovered_tables.get('error', 'Unknown error')
            }
    except Exception as e:
        return {
            "status": "error",
            "message": "Exception during database discovery",
            "error": str(e)
        }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
