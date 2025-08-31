-- =============================================
-- Platform Tables Initialization
-- =============================================
-- This script checks for all platform tables and creates missing ones
-- =============================================

DO $$
DECLARE
    expected_tables TEXT[] := ARRAY[
        'tenants',
        'employees', 
        'user_registry',
        'permissions',
        'roles',
        'role_permissions',
        'employee_roles',
        'employee_permission_overrides'
    ];
    missing_tables TEXT[] := ARRAY[]::TEXT[];
    expected_table TEXT;
    table_exists BOOLEAN;
    missing_count INTEGER := 0;
BEGIN
    -- Check each expected table
    FOREACH expected_table IN ARRAY expected_tables
    LOOP
        SELECT EXISTS (
            SELECT 1 FROM information_schema.tables 
            WHERE table_schema = 'platform_core' 
            AND table_name = expected_table
        ) INTO table_exists;
        
        IF NOT table_exists THEN
            missing_tables := array_append(missing_tables, expected_table);
            missing_count := missing_count + 1;
        END IF;
    END LOOP;
    
    -- Report status
    IF missing_count = 0 THEN
        RAISE NOTICE 'All platform tables exist - % tables found', array_length(expected_tables, 1);
    ELSE
        RAISE NOTICE 'Missing % platform tables: %', missing_count, array_to_string(missing_tables, ', ');
        RAISE NOTICE 'Creating missing platform tables...';
        
        -- Create the missing tables directly
        IF 'tenants' = ANY(missing_tables) THEN
            CREATE TABLE "platform_core"."tenants" (
                "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
                "slug" varchar(50) UNIQUE NOT NULL,
                "schema_name" varchar(63) UNIQUE NOT NULL,
                "name" varchar(255) NOT NULL,
                "display_name" varchar(255),
                "description" text,
                "tenant_type" varchar(50) NOT NULL,
                "industry" varchar(100),
                "industry_vertical" varchar(100),
                "company_size" varchar(50),
                "status" varchar(50) NOT NULL DEFAULT 'active',
                "subscription_tier" varchar(50) NOT NULL DEFAULT 'basic',
                "country_code" char(2),
                "data_residency" varchar(50),
                "compliance_level" varchar(50) DEFAULT 'basic',
                "max_users" integer DEFAULT 10,
                "max_agents" integer DEFAULT 100,
                "max_storage_gb" integer DEFAULT 10,
                "schema_created_at" timestamp,
                "schema_version" varchar(20) DEFAULT '1.0.0',
                "backup_enabled" boolean DEFAULT true,
                "created_at" timestamp DEFAULT (now()),
                "updated_at" timestamp DEFAULT (now()),
                "created_by" UUID,
                "updated_by" UUID
            );
            RAISE NOTICE 'Created tenants table';
        END IF;

        IF 'employees' = ANY(missing_tables) THEN
            CREATE TABLE "platform_core"."employees" (
                "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
                "employee_id" varchar(50) UNIQUE,
                "email" varchar(255) UNIQUE NOT NULL,
                "username" varchar(100) UNIQUE,
                "first_name" varchar(100) NOT NULL,
                "last_name" varchar(100) NOT NULL,
                "display_name" varchar(255),
                "avatar_url" text,
                "department" varchar(100),
                "job_title" varchar(100),
                "manager_id" UUID,
                "office_location" varchar(100),
                "access_level" varchar(50) NOT NULL DEFAULT 'basic',
                "password_hash" text,
                "must_change_password" boolean DEFAULT true,
                "password_changed_at" timestamp,
                "last_login_at" timestamp,
                "mfa_enabled" boolean DEFAULT true,
                "mfa_secret" text,
                "backup_codes" jsonb,
                "sso_provider" varchar(50),
                "sso_user_id" varchar(255),
                "status" varchar(50) NOT NULL DEFAULT 'active',
                "employment_type" varchar(50),
                "start_date" date,
                "end_date" date,
                "tenant_access_scope" varchar(50) DEFAULT 'all',
                "accessible_tenants" jsonb,
                "feature_permissions" jsonb DEFAULT '{}',
                "last_password_change" timestamp,
                "failed_login_attempts" integer DEFAULT 0,
                "locked_until" timestamp,
                "created_at" timestamp DEFAULT (now()),
                "updated_at" timestamp DEFAULT (now()),
                "created_by" UUID,
                "updated_by" UUID
            );
            RAISE NOTICE 'Created employees table';
        END IF;

        IF 'user_registry' = ANY(missing_tables) THEN
            CREATE TABLE "platform_core"."user_registry" (
                "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
                "tenant_id" UUID NOT NULL,
                "tenant_user_id" UUID NOT NULL,
                "email" varchar(255) NOT NULL,
                "status" varchar(50) NOT NULL,
                "user_type" varchar(50) NOT NULL,
                "first_login_at" timestamp,
                "last_login_at" timestamp,
                "total_logins" integer DEFAULT 0,
                "is_platform_admin" boolean DEFAULT false,
                "can_switch_tenants" boolean DEFAULT false,
                "created_at" timestamp DEFAULT (now()),
                "updated_at" timestamp DEFAULT (now())
            );
            RAISE NOTICE 'Created user_registry table';
        END IF;

        IF 'permissions' = ANY(missing_tables) THEN
            CREATE TABLE "platform_core"."permissions" (
                "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
                "permission_name" varchar(100) UNIQUE NOT NULL,
                "permission_category" varchar(50),
                "description" text,
                "is_dangerous" boolean DEFAULT false,
                "created_at" timestamp DEFAULT (now())
            );
            RAISE NOTICE 'Created permissions table';
        END IF;

        IF 'roles' = ANY(missing_tables) THEN
            CREATE TABLE "platform_core"."roles" (
                "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
                "role_name" varchar(100) UNIQUE NOT NULL,
                "description" text,
                "is_system_role" boolean DEFAULT true,
                "is_active" boolean DEFAULT true,
                "created_at" timestamp DEFAULT (now()),
                "updated_at" timestamp DEFAULT (now()),
                "created_by" UUID,
                "updated_by" UUID
            );
            RAISE NOTICE 'Created roles table';
        END IF;

        IF 'role_permissions' = ANY(missing_tables) THEN
            CREATE TABLE "platform_core"."role_permissions" (
                "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
                "role_id" UUID NOT NULL,
                "permission_id" UUID NOT NULL,
                "assigned_at" timestamp DEFAULT (now()),
                "assigned_by" UUID
            );
            CREATE UNIQUE INDEX ON "platform_core"."role_permissions" ("role_id", "permission_id");
            RAISE NOTICE 'Created role_permissions table';
        END IF;

        IF 'employee_roles' = ANY(missing_tables) THEN
            CREATE TABLE "platform_core"."employee_roles" (
                "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
                "employee_id" UUID NOT NULL,
                "role_id" UUID NOT NULL,
                "assigned_at" timestamp DEFAULT (now()),
                "assigned_by" UUID,
                "expires_at" timestamp
            );
            CREATE UNIQUE INDEX ON "platform_core"."employee_roles" ("employee_id", "role_id");
            RAISE NOTICE 'Created employee_roles table';
        END IF;

        IF 'employee_permission_overrides' = ANY(missing_tables) THEN
            CREATE TABLE "platform_core"."employee_permission_overrides" (
                "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
                "employee_id" UUID NOT NULL,
                "permission_id" UUID NOT NULL,
                "granted" boolean NOT NULL,
                "reason" text,
                "expires_at" timestamp,
                "created_at" timestamp DEFAULT (now()),
                "created_by" UUID
            );
            CREATE UNIQUE INDEX ON "platform_core"."employee_permission_overrides" ("employee_id", "permission_id");
            RAISE NOTICE 'Created employee_permission_overrides table';
        END IF;

        RAISE NOTICE 'Platform tables creation completed';
    END IF;
END $$;
