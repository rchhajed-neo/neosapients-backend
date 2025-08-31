-- =============================================================================
-- NeoSapients Database Seed Data (Aligned to Exact Schemas)
-- =============================================================================
-- This script populates the database with initial data for testing and development
-- using only the exact columns defined in the schema SQL files.
-- =============================================================================

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- =============================================================================
-- PLATFORM CORE DATA
-- =============================================================================

-- Employees (exact columns; no non-existent columns like role_slug etc.)
INSERT INTO platform_core.employees (
  id, employee_id, email, username, first_name, last_name,
  department, job_title, status, password_hash, must_change_password,
  created_at, updated_at
)
VALUES
  (gen_random_uuid(), 'EMP001', 'admin@neosapients.ai', 'admin', 'Admin', 'User', 'Administration', 'Platform Admin', 'active', crypt('neosapients@12', gen_salt('bf')), false, now(), now()),
  (gen_random_uuid(), 'EMP002', 'agent_developer@neosapients.ai', 'agentdev', 'Agent', 'Developer', 'Development', 'Agent Developer', 'active', crypt('neosapients@12', gen_salt('bf')), false, now(), now()),
  (gen_random_uuid(), 'EMP003', 'ops@neosapients.ai', 'ops', 'Platform', 'Ops', 'Operations', 'Platform Operations', 'active', crypt('neosapients@12', gen_salt('bf')), false, now(), now()),
  (gen_random_uuid(), 'EMP004', 'agent_ops@neosapients.ai', 'agentops', 'Agent', 'Ops', 'Operations', 'Agent Operations', 'active', crypt('neosapients@12', gen_salt('bf')), false, now(), now())
ON CONFLICT (email) DO NOTHING;

-- Roles (exact columns)
INSERT INTO platform_core.roles (
  id, role_name, description, is_system_role, is_active, created_at, updated_at
)
VALUES
  (gen_random_uuid(), 'Platform Administrator', 'Full platform administration access', true, true, now(), now()),
  (gen_random_uuid(), 'Platform Agent Developer', 'Agent development and deployment', true, true, now(), now()),
  (gen_random_uuid(), 'Platform Operations', 'Platform operations and monitoring', true, true, now(), now()),
  (gen_random_uuid(), 'Platform Agent Operations', 'Agent operations and management', true, true, now(), now())
ON CONFLICT DO NOTHING;

-- Permissions (exact columns)
INSERT INTO platform_core.permissions (
  id, permission_name, permission_category, description, is_dangerous, created_at
)
VALUES
  (gen_random_uuid(), 'user.read', 'user_management', 'Read user information', false, now()),
  (gen_random_uuid(), 'user.write', 'user_management', 'Create and update users', false, now()),
  (gen_random_uuid(), 'agent.deploy', 'agent_management', 'Deploy agents to environments', false, now()),
  (gen_random_uuid(), 'agent.read', 'agent_management', 'Read agent information', false, now()),
  (gen_random_uuid(), 'tenant.manage', 'tenant_management', 'Manage tenant organizations', true, now())
ON CONFLICT DO NOTHING;

-- Assign employee roles (exact columns)
WITH admin_emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1),
     agent_dev_emp AS (SELECT id FROM platform_core.employees WHERE email = 'agent_developer@neosapients.ai' LIMIT 1),
     ops_emp AS (SELECT id FROM platform_core.employees WHERE email = 'ops@neosapients.ai' LIMIT 1),
     agent_ops_emp AS (SELECT id FROM platform_core.employees WHERE email = 'agent_ops@neosapients.ai' LIMIT 1),
     platform_admin_role AS (SELECT id FROM platform_core.roles WHERE role_name = 'Platform Administrator' LIMIT 1),
     platform_agent_dev_role AS (SELECT id FROM platform_core.roles WHERE role_name = 'Platform Agent Developer' LIMIT 1),
     platform_ops_role AS (SELECT id FROM platform_core.roles WHERE role_name = 'Platform Operations' LIMIT 1),
     platform_agent_ops_role AS (SELECT id FROM platform_core.roles WHERE role_name = 'Platform Agent Operations' LIMIT 1)
INSERT INTO platform_core.employee_roles (id, employee_id, role_id, assigned_at, assigned_by)
SELECT gen_random_uuid(), admin_emp.id, platform_admin_role.id, now(), admin_emp.id FROM admin_emp, platform_admin_role
UNION ALL
SELECT gen_random_uuid(), agent_dev_emp.id, platform_agent_dev_role.id, now(), admin_emp.id FROM agent_dev_emp, platform_agent_dev_role, admin_emp
UNION ALL
SELECT gen_random_uuid(), ops_emp.id, platform_ops_role.id, now(), admin_emp.id FROM ops_emp, platform_ops_role, admin_emp
UNION ALL
SELECT gen_random_uuid(), agent_ops_emp.id, platform_agent_ops_role.id, now(), admin_emp.id FROM agent_ops_emp, platform_agent_ops_role, admin_emp
ON CONFLICT DO NOTHING;

-- Role permissions (exact columns)
WITH platform_admin_role AS (SELECT id FROM platform_core.roles WHERE role_name = 'Platform Administrator' LIMIT 1),
     platform_agent_dev_role AS (SELECT id FROM platform_core.roles WHERE role_name = 'Platform Agent Developer' LIMIT 1),
     admin_emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1),
     user_read_perm AS (SELECT id FROM platform_core.permissions WHERE permission_name = 'user.read' LIMIT 1),
     user_write_perm AS (SELECT id FROM platform_core.permissions WHERE permission_name = 'user.write' LIMIT 1),
     agent_deploy_perm AS (SELECT id FROM platform_core.permissions WHERE permission_name = 'agent.deploy' LIMIT 1),
     agent_read_perm AS (SELECT id FROM platform_core.permissions WHERE permission_name = 'agent.read' LIMIT 1),
     tenant_manage_perm AS (SELECT id FROM platform_core.permissions WHERE permission_name = 'tenant.manage' LIMIT 1)
INSERT INTO platform_core.role_permissions (id, role_id, permission_id, assigned_at, assigned_by)
SELECT gen_random_uuid(), platform_admin_role.id, user_read_perm.id, now(), admin_emp.id FROM platform_admin_role, user_read_perm, admin_emp
UNION ALL
SELECT gen_random_uuid(), platform_admin_role.id, user_write_perm.id, now(), admin_emp.id FROM platform_admin_role, user_write_perm, admin_emp
UNION ALL
SELECT gen_random_uuid(), platform_admin_role.id, tenant_manage_perm.id, now(), admin_emp.id FROM platform_admin_role, tenant_manage_perm, admin_emp
UNION ALL
SELECT gen_random_uuid(), platform_agent_dev_role.id, agent_deploy_perm.id, now(), admin_emp.id FROM platform_agent_dev_role, agent_deploy_perm, admin_emp
UNION ALL
SELECT gen_random_uuid(), platform_agent_dev_role.id, agent_read_perm.id, now(), admin_emp.id FROM platform_agent_dev_role, agent_read_perm, admin_emp
ON CONFLICT DO NOTHING;

-- Tenant (platform_core.tenants) with exact columns
INSERT INTO platform_core.tenants (
  id, slug, schema_name, name, display_name, description, tenant_type, industry, status,
  subscription_tier, schema_created_at, created_at, updated_at
)
VALUES (
  gen_random_uuid(), 'acmecorp', 'tenant_acmecorp', 'AcmeCorp', 'AcmeCorp',
  'Acme Corporation - Technology Solutions', 'company', 'Technology', 'active',
  'premium', now(), now(), now()
)
ON CONFLICT (slug) DO NOTHING;

-- =============================================================================
-- PLATFORM FEATURE TABLES (Agents, Deployments, Integrations)
-- =============================================================================

-- Agents (exact columns)
WITH admin_emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.agents (
  id, name, slug, description, agent_type, category, status, visibility, created_by, created_at, updated_at
)
VALUES
  (gen_random_uuid(), 'Customer Support Agent', 'customer-support', 'AI-powered customer support agent', 'chatbot', 'customer_service', 'active', 'public', (SELECT id FROM admin_emp), now(), now()),
  (gen_random_uuid(), 'Sales Assistant', 'sales-assistant', 'Intelligent sales assistant', 'assistant', 'sales', 'active', 'public', (SELECT id FROM admin_emp), now(), now()),
  (gen_random_uuid(), 'Data Analyst', 'data-analyst', 'AI data analysis agent', 'analyst', 'analytics', 'active', 'public', (SELECT id FROM admin_emp), now(), now())
ON CONFLICT (slug) DO NOTHING;

-- Agent versions (exact columns)
WITH admin_emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1),
     customer_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'customer-support' LIMIT 1),
     sales_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'sales-assistant' LIMIT 1),
     data_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'data-analyst' LIMIT 1)
INSERT INTO platform_core.agent_versions (
  id, agent_id, version, version_name, description, changelog, version_type, status, is_current,
  release_notes, approval_status, created_at, updated_at, created_by
)
SELECT gen_random_uuid(), customer_agent.id, '1.0.0', 'Initial Release', 'First stable version', 'Initial release with basic functionality', 'major', 'active', true, 'First stable version', 'approved', now(), now(), (SELECT id FROM admin_emp) FROM customer_agent
UNION ALL
SELECT gen_random_uuid(), sales_agent.id, '1.0.0', 'Initial Release', 'First stable version', 'Initial release with lead scoring', 'major', 'active', true, 'First stable version', 'approved', now(), now(), (SELECT id FROM admin_emp) FROM sales_agent
UNION ALL
SELECT gen_random_uuid(), data_agent.id, '1.0.0', 'Initial Release', 'First stable version', 'Initial release with data visualization', 'major', 'active', true, 'First stable version', 'approved', now(), now(), (SELECT id FROM admin_emp) FROM data_agent
ON CONFLICT DO NOTHING;

-- Agent traits (exact columns)
WITH customer_agent_version AS (
  SELECT id FROM platform_core.agent_versions WHERE version = '1.0.0' AND agent_id = (SELECT id FROM platform_core.agents WHERE slug = 'customer-support' LIMIT 1) LIMIT 1
),
sales_agent_version AS (
  SELECT id FROM platform_core.agent_versions WHERE version = '1.0.0' AND agent_id = (SELECT id FROM platform_core.agents WHERE slug = 'sales-assistant' LIMIT 1) LIMIT 1
),
data_agent_version AS (
  SELECT id FROM platform_core.agent_versions WHERE version = '1.0.0' AND agent_id = (SELECT id FROM platform_core.agents WHERE slug = 'data-analyst' LIMIT 1) LIMIT 1
)
INSERT INTO platform_core.agent_traits (
  id, agent_version_id, trait_id, trait_version, trait_name, trait_category, configuration, is_required, execution_priority, created_at, updated_at
)
SELECT gen_random_uuid(), customer_agent_version.id, 'multilingual-support', '1.0.0', 'Multilingual Support', 'communication', '{"languages": ["en", "es", "fr"], "default_language": "en"}'::jsonb, true, 10, now(), now() FROM customer_agent_version
UNION ALL
SELECT gen_random_uuid(), customer_agent_version.id, 'sentiment-analysis', '1.0.0', 'Sentiment Analysis', 'intelligence', '{"enabled": true, "threshold": 0.7}'::jsonb, true, 20, now(), now() FROM customer_agent_version
UNION ALL
SELECT gen_random_uuid(), sales_agent_version.id, 'lead-scoring', '1.0.0', 'Lead Scoring', 'sales', '{"algorithm": "weighted", "factors": ["engagement", "budget", "authority"]}'::jsonb, true, 15, now(), now() FROM sales_agent_version
UNION ALL
SELECT gen_random_uuid(), data_agent_version.id, 'data-visualization', '1.0.0', 'Data Visualization', 'analytics', '{"chart_types": ["bar", "line", "pie"], "export_formats": ["png", "pdf"]}'::jsonb, true, 25, now(), now() FROM data_agent_version
ON CONFLICT DO NOTHING;

-- Agent marketplace (exact columns)
WITH customer_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'customer-support' LIMIT 1),
     sales_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'sales-assistant' LIMIT 1),
     data_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'data-analyst' LIMIT 1)
INSERT INTO platform_core.agent_marketplace (
  id, agent_id, listing_title, short_description, long_description, listing_status, is_featured, is_recommended,
  tags, created_at, updated_at
)
SELECT gen_random_uuid(), customer_agent.id, 'Customer Support Agent', 'AI-powered customer support agent', 'Most popular customer support agent with multilingual support and sentiment analysis', 'active', true, true, '{"category": "customer-service", "type": "chatbot", "popularity": "high"}'::jsonb, now(), now() FROM customer_agent
UNION ALL
SELECT gen_random_uuid(), sales_agent.id, 'Sales Assistant', 'Intelligent sales assistant', 'Assistant with lead scoring and pipeline tracking', 'active', true, true, '{"category": "sales", "type": "assistant", "feature": "lead-generation"}'::jsonb, now(), now() FROM sales_agent
UNION ALL
SELECT gen_random_uuid(), data_agent.id, 'Data Analyst', 'AI data analysis agent', 'Data analysis with visualization capabilities', 'active', true, false, '{"category": "analytics", "type": "data", "feature": "visualization"}'::jsonb, now(), now() FROM data_agent
ON CONFLICT DO NOTHING;

-- Agent pricing (exact columns)
WITH customer_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'customer-support' LIMIT 1),
     sales_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'sales-assistant' LIMIT 1),
     data_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'data-analyst' LIMIT 1)
INSERT INTO platform_core.agent_pricing (
  id, agent_id, pricing_model_name, pricing_type, base_price, currency, billing_frequency, usage_unit, price_per_unit,
  included_units, tier_name, user_limit, deployment_limit, feature_limits, is_active, created_at, updated_at
)
SELECT gen_random_uuid(), customer_agent.id, 'Basic Plan', 'subscription', 29.99, 'USD', 'monthly', 'conversation', 0.05, 1000, 'basic', 5, 1, '{"basic_support": true, "email_support": true}'::jsonb, true, now(), now() FROM customer_agent
UNION ALL
SELECT gen_random_uuid(), customer_agent.id, 'Premium Plan', 'subscription', 99.99, 'USD', 'monthly', 'conversation', 0.03, 10000, 'premium', 25, 5, '{"priority_support": true, "phone_support": true, "customization": true}'::jsonb, true, now(), now() FROM customer_agent
UNION ALL
SELECT gen_random_uuid(), sales_agent.id, 'Standard Plan', 'subscription', 49.99, 'USD', 'monthly', 'lead', 0.10, 500, 'standard', 10, 2, '{"lead_scoring": true, "basic_analytics": true}'::jsonb, true, now(), now() FROM sales_agent
UNION ALL
SELECT gen_random_uuid(), sales_agent.id, 'Enterprise Plan', 'subscription', 199.99, 'USD', 'monthly', 'lead', 0.05, 50000, 'enterprise', 100, 20, '{"advanced_analytics": true, "custom_integrations": true, "dedicated_support": true}'::jsonb, true, now(), now() FROM sales_agent
UNION ALL
SELECT gen_random_uuid(), data_agent.id, 'Pro Plan', 'subscription', 79.99, 'USD', 'monthly', 'analysis', 0.15, 1000, 'pro', 15, 3, '{"data_visualization": true, "api_access": true, "export_capabilities": true}'::jsonb, true, now(), now() FROM data_agent
ON CONFLICT DO NOTHING;

-- Agent templates (ensure non-zero)
WITH admin_emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.agent_templates (
  id, name, slug, description, category, industry, use_case, complexity_level, template_config,
  default_traits, required_traits, optional_traits, version, is_public, created_by, created_at, updated_at
)
VALUES (
  gen_random_uuid(), 'Basic Chatbot Template', 'basic-chatbot-template', 'Starter template for chatbots', 'customer_service', 'Technology', 'Customer Support', 'low', '{"language":"en"}'::jsonb,
  '["multilingual-support"]'::jsonb, '["sentiment-analysis"]'::jsonb, '["lead-scoring"]'::jsonb, '1.0.0', true,
  (SELECT id FROM admin_emp), now(), now()
)
ON CONFLICT (slug) DO NOTHING;

-- Deployments (platform) minimal seed
INSERT INTO platform_core.environments (
  environment_id, environment_name, environment_type, isolation_level, status, created_at
)
VALUES
  (gen_random_uuid(), 'Production', 'production', 'shared', 'active', now()),
  (gen_random_uuid(), 'Staging', 'staging', 'shared', 'active', now())
ON CONFLICT DO NOTHING;

-- Deployment pipeline and related history/approval/resources (ensure non-zero)
WITH tnt AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1),
     env_src AS (SELECT environment_id FROM platform_core.environments WHERE environment_name = 'Staging' LIMIT 1),
     env_tgt AS (SELECT environment_id FROM platform_core.environments WHERE environment_name = 'Production' LIMIT 1),
     emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.deployment_pipelines (
  pipeline_id, pipeline_name, tenant_id, source_environment_id, target_environment_id, approval_required,
  testing_required, status, is_default, created_at, created_by
)
SELECT gen_random_uuid(), 'Default Pipeline', tnt.id, env_src.environment_id, env_tgt.environment_id, true, true, 'active', true, now(), emp.id
FROM tnt, env_src, env_tgt, emp
ON CONFLICT DO NOTHING;

WITH pipe AS (SELECT pipeline_id, target_environment_id, tenant_id FROM platform_core.deployment_pipelines LIMIT 1),
     emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.deployment_history (
  deployment_id, pipeline_id, target_type, target_id, target_version, target_name, environment_id, tenant_id,
  deployment_status, started_at, completed_at, started_by, deployment_config, success_details, approval_status, security_scan_status
)
SELECT gen_random_uuid(), pipe.pipeline_id, 'agent', (SELECT id FROM platform_core.agents LIMIT 1), '1.0.0', 'Initial Agent Deployment',
       pipe.target_environment_id, pipe.tenant_id, 'completed', now(), now(), emp.id, '{"strategy":"standard"}'::jsonb,
       'Deployment successful', 'approved', 'passed'
FROM pipe, emp
ON CONFLICT DO NOTHING;

WITH hist AS (SELECT deployment_id FROM platform_core.deployment_history LIMIT 1),
     emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.deployment_approvals (
  approval_id, deployment_id, required_approver_role, approver_id, approval_status, approval_notes, approved_at, business_justification, risk_level, created_at
)
SELECT gen_random_uuid(), hist.deployment_id, 'Platform Administrator', emp.id, 'approved', 'Initial approval', now(), 'Seed data', 'low', now()
FROM hist, emp
ON CONFLICT DO NOTHING;

WITH env AS (SELECT environment_id FROM platform_core.environments WHERE environment_name = 'Production' LIMIT 1),
     tnt AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1)
INSERT INTO platform_core.environment_resources (
  resource_id, environment_id, tenant_id, allocated_cpu_cores, allocated_memory_gb, allocated_storage_gb,
  current_cpu_usage, current_memory_usage, current_storage_usage, estimated_monthly_cost, resource_status, created_at, updated_at
)
SELECT gen_random_uuid(), env.environment_id, tnt.id, 2.0, 8.0, 100, 0.5, 3.2, 10, 120.00, 'healthy', now(), now()
FROM env, tnt
ON CONFLICT DO NOTHING;

-- Platform employee permission override (ensure non-zero)
WITH emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1),
     perm AS (SELECT id FROM platform_core.permissions WHERE permission_name = 'tenant.manage' LIMIT 1)
INSERT INTO platform_core.employee_permission_overrides (
  id, employee_id, permission_id, granted, reason, created_at
)
SELECT gen_random_uuid(), emp.id, perm.id, true, 'Seed elevated permission', now() FROM emp, perm
ON CONFLICT DO NOTHING;

-- Platform tenant agent subscriptions (ensure non-zero)
WITH tnt AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1),
     ag AS (SELECT id FROM platform_core.agents WHERE slug = 'customer-support' LIMIT 1)
INSERT INTO platform_core.tenant_agent_subscriptions (
  id, tenant_id, agent_id, subscription_type, subscription_status, agent_version, start_date, auto_renew, monthly_price,
  billing_cycle, deployment_approved, max_deployments, current_deployments, customization_level, custom_traits_allowed,
  config_override_allowed, support_level, sla_response_hours, created_at, updated_at
)
SELECT gen_random_uuid(), tnt.id, ag.id, 'standard', 'active', '1.0.0', now(), true, 49.99, 'monthly', true, 1, 0, 'basic', false, true, 'standard', 8, now(), now()
FROM tnt, ag
ON CONFLICT DO NOTHING;

-- Integrations (platform) minimal seed
WITH http_type AS (
  INSERT INTO platform_core.integration_types (
    id, type_name, type_slug, category, communication_pattern, supported_protocols, requires_persistent_connection,
    supports_bidirectional, supported_auth_methods, requires_credentials, is_active, created_by, created_at, updated_at
  )
  VALUES (
    gen_random_uuid(), 'HTTP API', 'http-api', 'generic', 'request_response', ARRAY['HTTP','HTTPS'], false,
    false, ARRAY['api_key','oauth2'], true, true, (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1), now(), now()
  )
  ON CONFLICT (type_slug) DO NOTHING
  RETURNING id
),
sf_type AS (
  INSERT INTO platform_core.integration_types (
    id, type_name, type_slug, category, communication_pattern, supported_protocols, requires_persistent_connection,
    supports_bidirectional, supported_auth_methods, requires_credentials, is_active, created_by, created_at, updated_at
  )
  VALUES (
    gen_random_uuid(), 'Salesforce', 'salesforce', 'crm', 'request_response', ARRAY['HTTP','HTTPS'], false,
    false, ARRAY['oauth2'], true, true, (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1), now(), now()
  )
  ON CONFLICT (type_slug) DO NOTHING
  RETURNING id
),
sf_template AS (
  INSERT INTO platform_core.integration_templates (
    id, name, slug, integration_type_id, category, complexity_level, description, is_active, is_public, created_by, created_at, updated_at
  )
  SELECT gen_random_uuid(), 'Salesforce Core', 'salesforce-core', COALESCE((SELECT id FROM sf_type), (SELECT id FROM platform_core.integration_types WHERE type_slug='salesforce')), 'crm', 'medium', 'Core Salesforce integration', true, true, (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1), now(), now()
  ON CONFLICT (slug) DO NOTHING
  RETURNING id
)
INSERT INTO platform_core.integration_template_versions (
  id, template_id, version_number, version_tag, is_current_version, released_by
)
SELECT gen_random_uuid(), COALESCE((SELECT id FROM sf_template), (SELECT id FROM platform_core.integration_templates WHERE slug='salesforce-core')), '1.0.0', 'v1', true, (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
ON CONFLICT DO NOTHING;

-- =============================================================================
-- TENANT ACMECORP DATA
-- =============================================================================

-- Users (exact columns)
WITH tenant AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1)
INSERT INTO tenant_acmecorp.users (
  id, tenant_id, email, username, first_name, last_name, status, password_hash,
  must_change_password, created_at, updated_at
)
SELECT gen_random_uuid(), tenant.id, 'admin@acmecorp.com', 'admin', 'Admin', 'User', 'active', crypt('neosapients@12', gen_salt('bf')), false, now(), now() FROM tenant
UNION ALL
SELECT gen_random_uuid(), tenant.id, 'ops@acmecorp.com', 'ops', 'Ops', 'User', 'active', crypt('neosapients@12', gen_salt('bf')), false, now(), now() FROM tenant
UNION ALL
SELECT gen_random_uuid(), tenant.id, 'agentops@acmecorp.com', 'agentops', 'Agent', 'Ops', 'active', crypt('neosapients@12', gen_salt('bf')), false, now(), now() FROM tenant
UNION ALL
SELECT gen_random_uuid(), tenant.id, 'user@acmecorp.com', 'user', 'Regular', 'User', 'active', crypt('neosapients@12', gen_salt('bf')), false, now(), now() FROM tenant
ON CONFLICT (email) DO NOTHING;

-- Roles (exact columns)
WITH tenant AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1)
INSERT INTO tenant_acmecorp.roles (
  id, tenant_id, role_name, description, is_system_role, is_active, created_at, updated_at
)
SELECT gen_random_uuid(), tenant.id, v.role_name, v.description, v.is_system_role, v.is_active, now(), now()
FROM tenant CROSS JOIN (VALUES
  ('tenant_admin', 'Tenant Administrator', true, true),
  ('tenant_manager', 'Tenant Manager', false, true),
  ('tenant_user', 'Tenant User', true, true)
) AS v(role_name, description, is_system_role, is_active)
ON CONFLICT DO NOTHING;

-- Permissions (exact columns)
WITH tenant AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1)
INSERT INTO tenant_acmecorp.permissions (
  id, tenant_id, permission_name, permission_category, description, is_system_permission, created_at, updated_at
)
SELECT gen_random_uuid(), tenant.id, v.permission_name, v.permission_category, v.description, v.is_system_permission, now(), now()
FROM tenant CROSS JOIN (VALUES
  ('tenant.user.read', 'user_management', 'Read tenant user information', true),
  ('tenant.user.write', 'user_management', 'Create and update tenant users', true),
  ('tenant.agent.deploy', 'agent_management', 'Deploy agents within tenant', true),
  ('tenant.agent.read', 'agent_management', 'Read tenant agent information', true)
) AS v(permission_name, permission_category, description, is_system_permission)
ON CONFLICT DO NOTHING;

-- Role permissions (exact columns)
WITH admin_user AS (SELECT id FROM tenant_acmecorp.users WHERE email = 'admin@acmecorp.com' LIMIT 1),
     admin_role AS (SELECT id FROM tenant_acmecorp.roles WHERE role_name = 'tenant_admin' LIMIT 1),
     user_role AS (SELECT id FROM tenant_acmecorp.roles WHERE role_name = 'tenant_user' LIMIT 1),
     user_read_perm AS (SELECT id FROM tenant_acmecorp.permissions WHERE permission_name = 'tenant.user.read' LIMIT 1),
     user_write_perm AS (SELECT id FROM tenant_acmecorp.permissions WHERE permission_name = 'tenant.user.write' LIMIT 1),
     agent_read_perm AS (SELECT id FROM tenant_acmecorp.permissions WHERE permission_name = 'tenant.agent.read' LIMIT 1)
INSERT INTO tenant_acmecorp.role_permissions (id, role_id, permission_id, assigned_at, assigned_by)
SELECT gen_random_uuid(), admin_role.id, user_read_perm.id, now(), (SELECT id FROM admin_user) FROM admin_role, user_read_perm
UNION ALL
SELECT gen_random_uuid(), admin_role.id, user_write_perm.id, now(), (SELECT id FROM admin_user) FROM admin_role, user_write_perm
UNION ALL
SELECT gen_random_uuid(), admin_role.id, agent_read_perm.id, now(), (SELECT id FROM admin_user) FROM admin_role, agent_read_perm
UNION ALL
SELECT gen_random_uuid(), user_role.id, user_read_perm.id, now(), (SELECT id FROM admin_user) FROM user_role, user_read_perm, admin_user
ON CONFLICT DO NOTHING;

-- User roles (exact columns)
WITH admin_user AS (SELECT id FROM tenant_acmecorp.users WHERE email = 'admin@acmecorp.com' LIMIT 1),
     admin_role AS (SELECT id FROM tenant_acmecorp.roles WHERE role_name = 'tenant_admin' LIMIT 1),
     user_user AS (SELECT id FROM tenant_acmecorp.users WHERE email = 'user@acmecorp.com' LIMIT 1),
     user_role AS (SELECT id FROM tenant_acmecorp.roles WHERE role_name = 'tenant_user' LIMIT 1)
INSERT INTO tenant_acmecorp.user_roles (id, user_id, role_id, assigned_at, assigned_by)
SELECT gen_random_uuid(), admin_user.id, admin_role.id, now(), admin_user.id FROM admin_user, admin_role
UNION ALL
SELECT gen_random_uuid(), user_user.id, user_role.id, now(), admin_user.id FROM user_user, user_role, admin_user
ON CONFLICT DO NOTHING;

-- Tenant deployments: create one agent deployment, then an agent instance and customization
WITH tenant AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1),
     platform_agent AS (SELECT id FROM platform_core.agents WHERE slug = 'customer-support' LIMIT 1)
INSERT INTO tenant_acmecorp.agent_deployments (
  id, tenant_id, platform_agent_id, agent_version, deployment_name, deployment_slug, description,
  environment, deployment_type, deployment_status, health_status, created_at, updated_at
)
SELECT gen_random_uuid(), tenant.id, platform_agent.id, '1.0.0', 'Customer Support Bot', 'cs-bot', 'Customer support deployment',
       'production', 'standard', 'active', 'healthy', now(), now()
FROM tenant, platform_agent
ON CONFLICT DO NOTHING;

WITH dep AS (SELECT id, tenant_id FROM tenant_acmecorp.agent_deployments WHERE deployment_slug = 'cs-bot' LIMIT 1)
INSERT INTO tenant_acmecorp.agent_instances (
  id, deployment_id, tenant_id, instance_name, instance_type, runtime_status, created_at, updated_at
)
SELECT gen_random_uuid(), dep.id, dep.tenant_id, 'Customer Support Bot Instance 1', 'primary', 'running', now(), now() FROM dep
ON CONFLICT DO NOTHING;

WITH dep AS (SELECT id, tenant_id FROM tenant_acmecorp.agent_deployments WHERE deployment_slug = 'cs-bot' LIMIT 1)
INSERT INTO tenant_acmecorp.agent_customizations (
  id, deployment_id, tenant_id, customization_type, customization_name, description, customization_data,
  is_active, priority, created_at, updated_at
)
SELECT gen_random_uuid(), dep.id, dep.tenant_id, 'branding', 'Brand Customization', 'Brand colors and logo', '{"company_name": "AcmeCorp", "primary_color": "#007bff"}', true, 100, now(), now() FROM dep
ON CONFLICT DO NOTHING;

-- Tenant configurations (exact columns)
WITH dep AS (SELECT id, tenant_id FROM tenant_acmecorp.agent_deployments WHERE deployment_slug = 'cs-bot' LIMIT 1)
INSERT INTO tenant_acmecorp.agent_configurations (
  id, deployment_id, tenant_id, config_category, config_key, config_value, config_source, is_override, created_at, updated_at
)
SELECT gen_random_uuid(), dep.id, dep.tenant_id, 'runtime', 'max_concurrent_sessions', '100'::jsonb, 'deployment', false, now(), now() FROM dep
ON CONFLICT DO NOTHING;

INSERT INTO tenant_acmecorp.environment_configurations (
  config_id, environment_name, notification_email, alert_on_failures, data_retention_days, encryption_required, created_at, updated_at
)
VALUES (gen_random_uuid(), 'production', 'alerts@acmecorp.com', true, 90, true, now(), now())
ON CONFLICT DO NOTHING;

-- Tenant integrations (exact columns)
WITH tenant AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1),
     tplv AS (
       SELECT id FROM platform_core.integration_template_versions WHERE template_id = (SELECT id FROM platform_core.integration_templates WHERE slug = 'salesforce-core' LIMIT 1) AND version_number = '1.0.0' LIMIT 1
     )
INSERT INTO tenant_acmecorp.tenant_integrations (
  id, tenant_id, integration_template_id, template_version_id, instance_name, environment, development_status,
  production_status, approval_status, created_by, created_at, updated_at
)
SELECT gen_random_uuid(), tenant.id,
       (SELECT template_id FROM platform_core.integration_template_versions WHERE id = (SELECT id FROM tplv)),
       (SELECT id FROM tplv), 'Salesforce Core', 'production', 'completed', 'active', 'approved', NULL, now(), now()
FROM tenant
ON CONFLICT DO NOTHING;

WITH tplv AS (
  SELECT id FROM platform_core.integration_template_versions WHERE template_id = (SELECT id FROM platform_core.integration_templates WHERE slug = 'salesforce-core' LIMIT 1) AND version_number = '1.0.0' LIMIT 1
)
INSERT INTO tenant_acmecorp.integration_configurations (
  id, template_version_id, config_key, config_category, resolution_strategy, static_value, created_at, updated_at
)
SELECT gen_random_uuid(), (SELECT id FROM tplv), 'api_base_url', 'connection', 'static', '"https://api.salesforce.com"'::jsonb, now(), now()
ON CONFLICT DO NOTHING;

WITH ti AS (SELECT id, tenant_id FROM tenant_acmecorp.tenant_integrations WHERE instance_name = 'Salesforce Core' LIMIT 1)
INSERT INTO tenant_acmecorp.integration_credentials (
  id, tenant_id, tenant_integration_id, credential_type, credential_name, credential_status, created_at, updated_at
)
SELECT gen_random_uuid(), ti.tenant_id, ti.id, 'oauth2', 'salesforce_oauth', 'active', now(), now() FROM ti
ON CONFLICT DO NOTHING;

-- Traits (ensure non-zero across trait tables)
WITH emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.traits (
  id, name, slug, category, trait_type, has_configuration, description, is_active, created_by, created_at, updated_at
)
VALUES
  (gen_random_uuid(), 'Core NLP', 'core-nlp', 'intelligence', 'behavioral', true, 'Natural Language Processing trait', true, (SELECT id FROM emp), now(), now()),
  (gen_random_uuid(), 'UI Styling', 'ui-styling', 'presentation', 'behavioral', false, 'Styling configuration trait', true, (SELECT id FROM emp), now(), now())
ON CONFLICT (slug) DO NOTHING;

WITH tr1 AS (SELECT id FROM platform_core.traits WHERE slug = 'core-nlp' LIMIT 1),
     tr2 AS (SELECT id FROM platform_core.traits WHERE slug = 'ui-styling' LIMIT 1),
     emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.trait_versions (
  id, trait_id, version_number, version_tag, is_current_version, release_date, released_by
)
SELECT gen_random_uuid(), tr1.id, '1.0.0', 'v1', true, now(), emp.id FROM tr1, emp
UNION ALL
SELECT gen_random_uuid(), tr2.id, '1.0.0', 'v1', true, now(), emp.id FROM tr2, emp
ON CONFLICT DO NOTHING;

WITH tr1 AS (SELECT id FROM platform_core.traits WHERE slug = 'core-nlp' LIMIT 1),
     emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.trait_configuration_templates (
  id, trait_id, template_name, configuration_data, description, is_default, created_by, created_at, updated_at
)
SELECT gen_random_uuid(), tr1.id, 'Default NLP Config', '{"language":"en","threshold":0.7}'::jsonb, 'Default NLP settings', true, emp.id, now(), now()
FROM tr1, emp
ON CONFLICT DO NOTHING;

WITH tr1 AS (SELECT id FROM platform_core.traits WHERE slug = 'core-nlp' LIMIT 1),
     tr2 AS (SELECT id FROM platform_core.traits WHERE slug = 'ui-styling' LIMIT 1),
     emp AS (SELECT id FROM platform_core.employees WHERE email = 'admin@neosapients.ai' LIMIT 1)
INSERT INTO platform_core.trait_dependencies (
  id, source_trait_id, target_trait_id, dependency_type, relationship_strength, is_active, is_enforced, created_by, created_at, updated_at
)
SELECT gen_random_uuid(), tr1.id, tr2.id, 'requires', 'required', true, true, emp.id, now(), now()
FROM tr1, tr2, emp
ON CONFLICT DO NOTHING;

-- Platform user registry (ensure non-zero)
WITH tnt AS (SELECT id FROM platform_core.tenants WHERE slug = 'acmecorp' LIMIT 1),
     tu AS (SELECT id, email FROM tenant_acmecorp.users WHERE email = 'admin@acmecorp.com' LIMIT 1)
INSERT INTO platform_core.user_registry (
  id, tenant_id, tenant_user_id, email, status, user_type, first_login_at, last_login_at, total_logins, is_platform_admin, created_at, updated_at
)
SELECT gen_random_uuid(), tnt.id, tu.id, tu.email, 'active', 'member', now(), now(), 1, false, now(), now()
FROM tnt, tu
ON CONFLICT DO NOTHING;

-- Tenant digital worker deployments (ensure non-zero)
INSERT INTO tenant_acmecorp.digital_worker_deployments (
  deployment_id, digital_worker_id, digital_worker_name, environment_name, deployment_status, total_agents,
  successful_agents, deployed_at, health_status
)
VALUES (
  gen_random_uuid(), gen_random_uuid(), 'Core DW', 'production', 'active', 1, 1, now(), 'healthy'
)
ON CONFLICT DO NOTHING;

-- Tenant user permission overrides (ensure non-zero)
WITH admin_user AS (SELECT id FROM tenant_acmecorp.users WHERE email = 'admin@acmecorp.com' LIMIT 1),
     user_write_perm AS (SELECT id FROM tenant_acmecorp.permissions WHERE permission_name = 'tenant.user.write' LIMIT 1)
INSERT INTO tenant_acmecorp.user_permission_overrides (
  id, user_id, permission_id, granted, reason, expires_at, created_at
)
SELECT gen_random_uuid(), admin_user.id, user_write_perm.id, true, 'Seed admin override', now() + interval '1 year', now()
FROM admin_user, user_write_perm
ON CONFLICT DO NOTHING;

-- =============================================================================
-- SUMMARY (aligned to exact tables)
-- =============================================================================

SELECT 
  'PLATFORM CORE' as schema_name,
  (SELECT count(*) FROM platform_core.employees) AS employees,
  (SELECT count(*) FROM platform_core.roles) AS roles,
  (SELECT count(*) FROM platform_core.employee_roles) AS employee_roles,
  (SELECT count(*) FROM platform_core.permissions) AS permissions,
  (SELECT count(*) FROM platform_core.role_permissions) AS role_permissions,
  (SELECT count(*) FROM platform_core.tenants) AS tenants,
  (SELECT count(*) FROM platform_core.agents) AS agents,
  (SELECT count(*) FROM platform_core.agent_versions) AS agent_versions,
  (SELECT count(*) FROM platform_core.agent_traits) AS agent_traits,
  (SELECT count(*) FROM platform_core.agent_marketplace) AS agent_marketplace,
  (SELECT count(*) FROM platform_core.agent_pricing) AS agent_pricing,
  (SELECT count(*) FROM platform_core.tenant_agent_subscriptions) AS tenant_agent_subscriptions,
  (SELECT count(*) FROM platform_core.environments) AS environments,
  (SELECT count(*) FROM platform_core.integration_types) AS integration_types,
  (SELECT count(*) FROM platform_core.integration_templates) AS integration_templates,
  (SELECT count(*) FROM platform_core.integration_template_versions) AS integration_template_versions
UNION ALL
SELECT 
  'TENANT ACMECORP' as schema_name,
  (SELECT count(*) FROM tenant_acmecorp.users) AS users,
  (SELECT count(*) FROM tenant_acmecorp.roles) AS roles,
  (SELECT count(*) FROM tenant_acmecorp.user_roles) AS user_roles,
  (SELECT count(*) FROM tenant_acmecorp.permissions) AS permissions,
  (SELECT count(*) FROM tenant_acmecorp.role_permissions) AS role_permissions,
  (SELECT count(*) FROM tenant_acmecorp.agent_deployments) AS agent_deployments,
  (SELECT count(*) FROM tenant_acmecorp.digital_worker_deployments) AS digital_worker_deployments,
  (SELECT count(*) FROM tenant_acmecorp.agent_instances) AS agent_instances,
  (SELECT count(*) FROM tenant_acmecorp.agent_customizations) AS agent_customizations,
  (SELECT count(*) FROM tenant_acmecorp.agent_configurations) AS agent_configurations,
  (SELECT count(*) FROM tenant_acmecorp.environment_configurations) AS environment_configurations,
  (SELECT count(*) FROM tenant_acmecorp.tenant_integrations) AS tenant_integrations,
  (SELECT count(*) FROM tenant_acmecorp.integration_configurations) AS integration_configurations,
  (SELECT count(*) FROM tenant_acmecorp.integration_credentials) AS integration_credentials,
  (SELECT count(*) FROM tenant_acmecorp.user_permission_overrides) AS user_permission_overrides,
  NULL::bigint as placeholder;
