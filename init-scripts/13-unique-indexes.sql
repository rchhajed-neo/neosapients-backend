-- =============================================
-- Add Unique Indexes to Prevent Duplicates
-- =============================================
-- This script adds unique indexes on key tenant tables to prevent duplicate rows.
-- It is safe to run multiple times due to IF NOT EXISTS clauses.

-- Tenant schema: enforce uniqueness
-- Roles: unique per tenant by role_name
CREATE UNIQUE INDEX IF NOT EXISTS idx_tenant_roles_tenant_role_name
ON tenant_acmecorp.roles (tenant_id, role_name);

-- Permissions: unique per tenant by permission_name
CREATE UNIQUE INDEX IF NOT EXISTS idx_tenant_permissions_tenant_permission_name
ON tenant_acmecorp.permissions (tenant_id, permission_name);

-- Role permissions: unique pair
CREATE UNIQUE INDEX IF NOT EXISTS idx_tenant_role_permissions_unique
ON tenant_acmecorp.role_permissions (role_id, permission_id);

-- User roles: unique pair
CREATE UNIQUE INDEX IF NOT EXISTS idx_tenant_user_roles_unique
ON tenant_acmecorp.user_roles (user_id, role_id);

-- User permission overrides: unique pair
CREATE UNIQUE INDEX IF NOT EXISTS idx_tenant_user_permission_overrides_unique
ON tenant_acmecorp.user_permission_overrides (user_id, permission_id);

-- Users: email already unique; enforce optional username uniqueness per tenant if present
DO $$
BEGIN
    IF EXISTS (
        SELECT 1 FROM information_schema.columns 
        WHERE table_schema = 'tenant_acmecorp' 
          AND table_name = 'users'
          AND column_name = 'username'
    ) THEN
        CREATE UNIQUE INDEX IF NOT EXISTS idx_tenant_users_tenant_username
        ON tenant_acmecorp.users (tenant_id, username)
        WHERE username IS NOT NULL;
    END IF;
END $$;

-- Optional: enforce tenant_integrations instance_name uniqueness per tenant
DO $$
BEGIN
    IF EXISTS (
        SELECT 1 FROM information_schema.tables 
        WHERE table_schema = 'tenant_acmecorp' 
          AND table_name = 'tenant_integrations'
    ) THEN
        CREATE UNIQUE INDEX IF NOT EXISTS idx_tenant_integrations_tenant_instance_name
        ON tenant_acmecorp.tenant_integrations (tenant_id, instance_name);
    END IF;
END $$;


