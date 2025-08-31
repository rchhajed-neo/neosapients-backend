-- =============================================
-- Base Schema Initialization
-- =============================================
-- This script creates the base platform and tenant schemas
-- Runs only if schemas don't already exist
-- =============================================

-- Enable necessary extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Check and create base schemas
DO $$
DECLARE
    platform_schema_exists BOOLEAN;
    tenant_schema_exists BOOLEAN;
BEGIN
    -- Check if platform_core schema exists
    SELECT EXISTS (
        SELECT 1 FROM information_schema.schemata 
        WHERE schema_name = 'platform_core'
    ) INTO platform_schema_exists;
    
    -- Check if tenant_acmecorp schema exists
    SELECT EXISTS (
        SELECT 1 FROM information_schema.schemata 
        WHERE schema_name = 'tenant_acmecorp'
    ) INTO tenant_schema_exists;
    
    -- Create platform_core schema if it doesn't exist
    IF NOT platform_schema_exists THEN
        CREATE SCHEMA platform_core;
        RAISE NOTICE 'Created platform_core schema';
    ELSE
        RAISE NOTICE 'platform_core schema already exists - skipping';
    END IF;
    
    -- Create tenant_acmecorp schema if it doesn't exist
    IF NOT tenant_schema_exists THEN
        CREATE SCHEMA tenant_acmecorp;
        RAISE NOTICE 'Created tenant_acmecorp schema';
    ELSE
        RAISE NOTICE 'tenant_acmecorp schema already exists - skipping';
    END IF;
END $$;
