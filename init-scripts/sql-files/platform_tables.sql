CREATE SCHEMA "platform_core";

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

CREATE TABLE "platform_core"."permissions" (
  "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
  "permission_name" varchar(100) UNIQUE NOT NULL,
  "permission_category" varchar(50),
  "description" text,
  "is_dangerous" boolean DEFAULT false,
  "created_at" timestamp DEFAULT (now())
);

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

CREATE TABLE "platform_core"."role_permissions" (
  "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
  "role_id" UUID NOT NULL,
  "permission_id" UUID NOT NULL,
  "assigned_at" timestamp DEFAULT (now()),
  "assigned_by" UUID
);

CREATE TABLE "platform_core"."employee_roles" (
  "id" UUID PRIMARY KEY DEFAULT (gen_random_uuid()),
  "employee_id" UUID NOT NULL,
  "role_id" UUID NOT NULL,
  "assigned_at" timestamp DEFAULT (now()),
  "assigned_by" UUID,
  "expires_at" timestamp
);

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

CREATE UNIQUE INDEX ON "platform_core"."role_permissions" ("role_id", "permission_id");

CREATE UNIQUE INDEX ON "platform_core"."employee_roles" ("employee_id", "role_id");

CREATE UNIQUE INDEX ON "platform_core"."employee_permission_overrides" ("employee_id", "permission_id");

COMMENT ON TABLE "platform_core"."tenants" IS 'Customer organizations with multi-tenant isolation';

COMMENT ON TABLE "platform_core"."employees" IS 'Platform company staff with hierarchical management';

COMMENT ON TABLE "platform_core"."user_registry" IS 'Cross-tenant user registry for platform operations';

COMMENT ON TABLE "platform_core"."permissions" IS 'Platform-level permissions for employees';

COMMENT ON TABLE "platform_core"."roles" IS 'Platform-level roles for employees';

COMMENT ON TABLE "platform_core"."role_permissions" IS 'Role-permission assignments';

COMMENT ON TABLE "platform_core"."employee_roles" IS 'Employee-role assignments';

COMMENT ON TABLE "platform_core"."employee_permission_overrides" IS 'Individual permission overrides for employees';

ALTER TABLE "platform_core"."tenants" ADD FOREIGN KEY ("created_by") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."tenants" ADD FOREIGN KEY ("updated_by") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."employees" ADD FOREIGN KEY ("manager_id") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."employees" ADD FOREIGN KEY ("created_by") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."employees" ADD FOREIGN KEY ("updated_by") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."user_registry" ADD FOREIGN KEY ("tenant_id") REFERENCES "platform_core"."tenants" ("id");

ALTER TABLE "platform_core"."roles" ADD FOREIGN KEY ("created_by") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."roles" ADD FOREIGN KEY ("updated_by") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."role_permissions" ADD FOREIGN KEY ("role_id") REFERENCES "platform_core"."roles" ("id");

ALTER TABLE "platform_core"."role_permissions" ADD FOREIGN KEY ("permission_id") REFERENCES "platform_core"."permissions" ("id");

ALTER TABLE "platform_core"."role_permissions" ADD FOREIGN KEY ("assigned_by") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."employee_roles" ADD FOREIGN KEY ("employee_id") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."employee_roles" ADD FOREIGN KEY ("role_id") REFERENCES "platform_core"."roles" ("id");

ALTER TABLE "platform_core"."employee_roles" ADD FOREIGN KEY ("assigned_by") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."employee_permission_overrides" ADD FOREIGN KEY ("employee_id") REFERENCES "platform_core"."employees" ("id");

ALTER TABLE "platform_core"."employee_permission_overrides" ADD FOREIGN KEY ("permission_id") REFERENCES "platform_core"."permissions" ("id");

ALTER TABLE "platform_core"."employee_permission_overrides" ADD FOREIGN KEY ("created_by") REFERENCES "platform_core"."employees" ("id");
