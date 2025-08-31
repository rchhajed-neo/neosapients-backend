from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import QueuePool
from typing import Generator
import logging

from app.core.config import settings

# Configure logging
logger = logging.getLogger(__name__)

# Log database connection attempt (reduced in non-DEBUG)
if getattr(settings.app, "DEBUG", False):
    logger.info(f"Attempting to connect to database with URL: {settings.db.URL}")
    logger.info(f"Database pool settings: size={settings.db.POOL_SIZE}, max_overflow={settings.db.MAX_OVERFLOW}")

# Database engine - connects to existing PostgreSQL database created by Docker
engine = create_engine(
    settings.db.URL,
    poolclass=QueuePool,
    pool_size=settings.db.POOL_SIZE,
    max_overflow=settings.db.MAX_OVERFLOW,
    pool_pre_ping=True,
    echo=settings.app.DEBUG
)

# Session factory for database operations
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Declarative base for ORM models - ONLY for mapping existing tables, not creation
Base = declarative_base()

# Metadata object (not used for table creation, only for reflection if needed)
metadata = MetaData()

def get_db() -> Generator[Session, None, None]:
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"Database session error: {e}")
        db.rollback()
        raise
    finally:
        db.close()

def init_db() -> None:
    """
    Database initialization - REMOVED TABLE CREATION
    Tables should already exist from Docker init scripts
    This function is kept for backward compatibility but does nothing
    """
    logger.info("Database initialization - tables should already exist from Docker setup")
    pass

def check_db_connection() -> bool:
    """Check database connection"""
    try:
        logger.info("Testing database connection...")
        from sqlalchemy import text
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            logger.info("Database connection successful")
            return True
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        logger.error(f"Connection error type: {type(e).__name__}")
        logger.error(f"Connection error details: {str(e)}")
        return False

def fetch_all_tables_from_database() -> dict:
    """Dynamically fetch ALL tables from PostgreSQL - no hardcoded expectations"""
    try:
        logger.info("Dynamically fetching ALL tables from PostgreSQL...")
        from sqlalchemy import text
        
        with engine.connect() as connection:
            # Get all schemas and their tables
            all_tables_query = text("""
                SELECT 
                    table_schema,
                    table_name,
                    table_type
                FROM information_schema.tables 
                WHERE table_schema NOT IN ('information_schema', 'pg_catalog', 'pg_toast')
                ORDER BY table_schema, table_name
            """)
            result = connection.execute(all_tables_query)
            
            # Organize tables by schema
            schemas = {}
            total_tables = 0
            
            for row in result:
                schema_name = row[0]
                table_name = row[1]
                table_type = row[2]
                
                if schema_name not in schemas:
                    schemas[schema_name] = {
                        'tables': [],
                        'count': 0,
                        'table_details': {}
                    }
                
                schemas[schema_name]['tables'].append(table_name)
                schemas[schema_name]['table_details'][table_name] = {
                    'type': table_type,
                    'full_name': f"{schema_name}.{table_name}"
                }
                schemas[schema_name]['count'] += 1
                total_tables += 1
            
            # Log discovered schemas and tables
            logger.info(f"🔍 Discovered {len(schemas)} schemas with {total_tables} total tables:")
            
            for schema_name, schema_info in schemas.items():
                logger.info(f"  📁 Schema: {schema_name} ({schema_info['count']} tables)")
                for table_name in schema_info['tables']:
                    logger.info(f"    ✓ {schema_name}.{table_name}")
            
            database_info = {
                'schemas': schemas,
                'total_schemas': len(schemas),
                'total_tables': total_tables,
                'discovery_successful': True,
                'timestamp': 'runtime'
            }
            
            logger.info(f"✅ Database discovery complete: {len(schemas)} schemas, {total_tables} tables")
            return database_info
            
    except Exception as e:
        logger.error(f"Failed to fetch tables from database: {e}")
        logger.error(f"Error type: {type(e).__name__}")
        logger.error(f"Error details: {str(e)}")
        return {
            'error': str(e),
            'discovery_successful': False,
            'schemas': {},
            'total_schemas': 0,
            'total_tables': 0
        }

def get_all_table_row_counts(discovered_tables: dict = None) -> dict:
    """Dynamically get row counts for ALL discovered tables"""
    try:
        logger.info("Fetching row counts for all discovered tables...")
        from sqlalchemy import text
        
        # If no discovered tables provided, fetch them first
        if not discovered_tables:
            discovered_tables = fetch_all_tables_from_database()
        
        if not discovered_tables.get('discovery_successful', False):
            return {'error': 'Could not discover tables'}
        
        row_counts = {}
        total_rows = 0
        
        with engine.connect() as connection:
            for schema_name, schema_info in discovered_tables['schemas'].items():
                schema_counts = {}
                schema_total = 0
                
                for table_name in schema_info['tables']:
                    full_table_name = f"{schema_name}.{table_name}"
                    try:
                        count_query = text(f"SELECT COUNT(*) FROM {full_table_name}")
                        result = connection.execute(count_query)
                        count = result.scalar()
                        schema_counts[table_name] = count
                        schema_total += count
                        total_rows += count
                        logger.info(f"  {full_table_name}: {count:,} rows")
                    except Exception as e:
                        logger.warning(f"  {full_table_name}: Error getting count - {e}")
                        schema_counts[table_name] = 'Error'
                
                row_counts[schema_name] = {
                    'tables': schema_counts,
                    'schema_total': schema_total
                }
        
        row_counts['grand_total'] = total_rows
        logger.info(f"📊 Total rows across all tables: {total_rows:,}")
        
        return row_counts
        
    except Exception as e:
        logger.error(f"Failed to get table row counts: {e}")
        return {'error': str(e)}
