-- =============================================
-- Tenant Tables Initialization
-- =============================================
-- This script checks for all tenant tables and creates missing ones
-- =============================================

DO $$
DECLARE
    expected_tables TEXT[] := ARRAY[
        'users',
        'permissions',
        'roles',
        'role_permissions',
        'user_roles',
        'user_permission_overrides'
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
            WHERE table_schema = 'tenant_acmecorp' 
            AND table_name = expected_table
        ) INTO table_exists;
        
        IF NOT table_exists THEN
            missing_tables := array_append(missing_tables, expected_table);
            missing_count := missing_count + 1;
        END IF;
    END LOOP;
    
    -- Report status
    IF missing_count = 0 THEN
        RAISE NOTICE 'All tenant tables exist - % tables found', array_length(expected_tables, 1);
    ELSE
        RAISE NOTICE 'Missing % tenant tables: %', missing_count, array_to_string(missing_tables, ', ');
        RAISE NOTICE 'Creating missing tenant tables...';
        
        -- Create the missing tables directly
        IF 'users' = ANY(missing_tables) THEN
            CREATE TABLE "tenant_acmecorp"."users" (
                "id" uuid PRIMARY KEY DEFAULT (gen_random_uuid()),
                "tenant_id" uuid NOT NULL,
                "email" varchar(255) UNIQUE NOT NULL,
                "username" varchar(100),
                "first_name" varchar(100),
                "last_name" varchar(100),
                "display_name" varchar(255),
                "avatar_url" text,
                "phone_number" varchar(20),
                "timezone" varchar(50) DEFAULT 'UTC',
                "locale" varchar(10) DEFAULT 'en-US',
                "status" varchar(50) NOT NULL DEFAULT 'active',
                "user_type" varchar(50) NOT NULL DEFAULT 'member',
                "password_hash" text,
                "must_change_password" boolean DEFAULT false,
                "password_changed_at" timestamp,
                "last_login_at" timestamp,
                "login_attempts" integer DEFAULT 0,
                "locked_until" timestamp,
                "mfa_enabled" boolean DEFAULT false,
                "mfa_secret" text,
                "backup_codes" jsonb,
                "external_auth_provider" varchar(50),
                "external_auth_id" varchar(255),
                "preferences" jsonb DEFAULT '{}',
                "notification_settings" jsonb DEFAULT '{"email": true, "browser": true, "mobile": false}',
                "onboarding_completed" boolean DEFAULT false,
                "last_seen_at" timestamp,
                "feature_flags" jsonb DEFAULT '{}',
                "created_at" timestamp DEFAULT (now()),
                "updated_at" timestamp DEFAULT (now()),
                "created_by" uuid,
                "updated_by" uuid
            );
            RAISE NOTICE 'Created users table';
        END IF;

        IF 'permissions' = ANY(missing_tables) THEN
            CREATE TABLE "tenant_acmecorp"."permissions" (
                "id" uuid PRIMARY KEY DEFAULT (gen_random_uuid()),
                "tenant_id" uuid NOT NULL,
                "permission_name" varchar(100) NOT NULL,
                "permission_category" varchar(50),
                "description" text,
                "is_system_permission" boolean DEFAULT true,
                "created_at" timestamp DEFAULT (now()),
                "updated_at" timestamp DEFAULT (now()),
                "created_by" uuid,
                "updated_by" uuid
            );
            RAISE NOTICE 'Created permissions table';
        END IF;

        IF 'roles' = ANY(missing_tables) THEN
            CREATE TABLE "tenant_acmecorp"."roles" (
                "id" uuid PRIMARY KEY DEFAULT (gen_random_uuid()),
                "tenant_id" uuid NOT NULL,
                "role_name" varchar(100) NOT NULL,
                "description" text,
                "is_system_role" boolean DEFAULT false,
                "is_active" boolean DEFAULT true,
                "created_at" timestamp DEFAULT (now()),
                "updated_at" timestamp DEFAULT (now()),
                "created_by" uuid,
                "updated_by" uuid
            );
            RAISE NOTICE 'Created roles table';
        END IF;

        IF 'role_permissions' = ANY(missing_tables) THEN
            CREATE TABLE "tenant_acmecorp"."role_permissions" (
                "id" uuid PRIMARY KEY DEFAULT (gen_random_uuid()),
                "role_id" uuid NOT NULL,
                "permission_id" uuid NOT NULL,
                "assigned_at" timestamp DEFAULT (now()),
                "assigned_by" uuid
            );
            RAISE NOTICE 'Created role_permissions table';
        END IF;

        IF 'user_roles' = ANY(missing_tables) THEN
            CREATE TABLE "tenant_acmecorp"."user_roles" (
                "id" uuid PRIMARY KEY DEFAULT (gen_random_uuid()),
                "user_id" uuid NOT NULL,
                "role_id" uuid NOT NULL,
                "assigned_at" timestamp DEFAULT (now()),
                "assigned_by" uuid,
                "expires_at" timestamp
            );
            RAISE NOTICE 'Created user_roles table';
        END IF;

        IF 'user_permission_overrides' = ANY(missing_tables) THEN
            CREATE TABLE "tenant_acmecorp"."user_permission_overrides" (
                "id" uuid PRIMARY KEY DEFAULT (gen_random_uuid()),
                "user_id" uuid NOT NULL,
                "permission_id" uuid NOT NULL,
                "granted" boolean NOT NULL,
                "reason" text,
                "expires_at" timestamp,
                "created_at" timestamp DEFAULT (now()),
                "created_by" uuid
            );
            RAISE NOTICE 'Created user_permission_overrides table';
        END IF;

        RAISE NOTICE 'Tenant tables creation completed';
    END IF;
END $$;
