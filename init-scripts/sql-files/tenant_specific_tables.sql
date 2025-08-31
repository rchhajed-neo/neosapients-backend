CREATE SCHEMA "tenant_acmecorp";

CREATE TABLE "tenant_acmecorp"."users" (
  "id" uuid PRIMARY KEY,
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

CREATE TABLE "tenant_acmecorp"."permissions" (
  "id" uuid PRIMARY KEY,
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

CREATE TABLE "tenant_acmecorp"."roles" (
  "id" uuid PRIMARY KEY,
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

CREATE TABLE "tenant_acmecorp"."role_permissions" (
  "id" uuid PRIMARY KEY,
  "role_id" uuid NOT NULL,
  "permission_id" uuid NOT NULL,
  "assigned_at" timestamp DEFAULT (now()),
  "assigned_by" uuid
);

CREATE TABLE "tenant_acmecorp"."user_roles" (
  "id" uuid PRIMARY KEY,
  "user_id" uuid NOT NULL,
  "role_id" uuid NOT NULL,
  "assigned_at" timestamp DEFAULT (now()),
  "assigned_by" uuid,
  "expires_at" timestamp
);

CREATE TABLE "tenant_acmecorp"."user_permission_overrides" (
  "id" uuid PRIMARY KEY,
  "user_id" uuid NOT NULL,
  "permission_id" uuid NOT NULL,
  "granted" boolean NOT NULL,
  "reason" text,
  "expires_at" timestamp,
  "created_at" timestamp DEFAULT (now()),
  "created_by" uuid
);

COMMENT ON COLUMN "tenant_acmecorp"."users"."tenant_id" IS 'References platform_core.tenants(id)';

COMMENT ON COLUMN "tenant_acmecorp"."permissions"."tenant_id" IS 'References platform_core.tenants(id)';

COMMENT ON COLUMN "tenant_acmecorp"."roles"."tenant_id" IS 'References platform_core.tenants(id)';

ALTER TABLE "tenant_acmecorp"."permissions" ADD FOREIGN KEY ("created_by") REFERENCES "tenant_acmecorp"."users" ("id");

ALTER TABLE "tenant_acmecorp"."permissions" ADD FOREIGN KEY ("updated_by") REFERENCES "tenant_acmecorp"."users" ("id");

ALTER TABLE "tenant_acmecorp"."roles" ADD FOREIGN KEY ("created_by") REFERENCES "tenant_acmecorp"."users" ("id");

ALTER TABLE "tenant_acmecorp"."roles" ADD FOREIGN KEY ("updated_by") REFERENCES "tenant_acmecorp"."users" ("id");

ALTER TABLE "tenant_acmecorp"."role_permissions" ADD FOREIGN KEY ("role_id") REFERENCES "tenant_acmecorp"."roles" ("id");

ALTER TABLE "tenant_acmecorp"."role_permissions" ADD FOREIGN KEY ("permission_id") REFERENCES "tenant_acmecorp"."permissions" ("id");

ALTER TABLE "tenant_acmecorp"."role_permissions" ADD FOREIGN KEY ("assigned_by") REFERENCES "tenant_acmecorp"."users" ("id");

ALTER TABLE "tenant_acmecorp"."user_roles" ADD FOREIGN KEY ("user_id") REFERENCES "tenant_acmecorp"."users" ("id");

ALTER TABLE "tenant_acmecorp"."user_roles" ADD FOREIGN KEY ("role_id") REFERENCES "tenant_acmecorp"."roles" ("id");

ALTER TABLE "tenant_acmecorp"."user_roles" ADD FOREIGN KEY ("assigned_by") REFERENCES "tenant_acmecorp"."users" ("id");

ALTER TABLE "tenant_acmecorp"."user_permission_overrides" ADD FOREIGN KEY ("user_id") REFERENCES "tenant_acmecorp"."users" ("id");

ALTER TABLE "tenant_acmecorp"."user_permission_overrides" ADD FOREIGN KEY ("permission_id") REFERENCES "tenant_acmecorp"."permissions" ("id");

ALTER TABLE "tenant_acmecorp"."user_permission_overrides" ADD FOREIGN KEY ("created_by") REFERENCES "tenant_acmecorp"."users" ("id");
