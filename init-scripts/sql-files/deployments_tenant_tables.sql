-- Tenant Schema - Deployments Related Tables
-- This script creates tenant-specific tables for deployment management
-- Replace 'tenant_acmecorp' with actual tenant schema name

-- Create agent_deployments table
CREATE TABLE tenant_acmecorp.agent_deployments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES platform_core.tenants(id),
    subscription_id UUID, -- References tenant subscription table
    platform_agent_id UUID, -- References platform agent
    agent_version VARCHAR(20),
    deployment_name VARCHAR(255) NOT NULL,
    deployment_slug VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    environment VARCHAR(50) DEFAULT 'production',
    deployment_type VARCHAR(50) DEFAULT 'standard',
    deployment_status VARCHAR(50) DEFAULT 'pending',
    health_status VARCHAR(50) DEFAULT 'unknown',
    allocated_cpu DECIMAL(4,2),
    allocated_memory INTEGER, -- MB
    allocated_storage INTEGER, -- GB
    custom_configuration JSONB,
    environment_variables JSONB,
    integration_endpoints JSONB,
    performance_metrics JSONB,
    uptime_percentage DECIMAL(5,2),
    last_health_check TIMESTAMP WITH TIME ZONE,
    deployed_at TIMESTAMP WITH TIME ZONE,
    last_updated TIMESTAMP WITH TIME ZONE,
    last_restart TIMESTAMP WITH TIME ZONE,
    -- Consolidated Critical Fields
    approval_status VARCHAR(50) DEFAULT 'pending' CHECK (approval_status IN ('pending', 'approved', 'rejected', 'auto_approved')),
    security_scan_status VARCHAR(50) DEFAULT 'pending' CHECK (security_scan_status IN ('pending', 'passed', 'failed', 'requires_review')),
    monitoring_config JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID, -- References tenant user table
    updated_by UUID -- References tenant user table
);

-- Create digital_worker_deployments table
CREATE TABLE tenant_acmecorp.digital_worker_deployments (
    deployment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    digital_worker_id UUID, -- References digital worker definition
    digital_worker_name VARCHAR(200) NOT NULL,
    environment_name VARCHAR(100),
    deployment_status VARCHAR(50) DEFAULT 'pending',
    constituent_agents JSONB,
    total_agents INTEGER DEFAULT 0,
    successful_agents INTEGER DEFAULT 0,
    deployment_config JSONB,
    deployed_at TIMESTAMP WITH TIME ZONE,
    deployed_by UUID, -- References tenant user table
    last_health_check TIMESTAMP WITH TIME ZONE,
    health_status VARCHAR(50) DEFAULT 'unknown',
    uptime_percentage DECIMAL(5,2),
    last_error TEXT,
    error_count INTEGER DEFAULT 0,
    deployment_notes TEXT
);

-- Create indexes for better performance
CREATE INDEX idx_agent_deployments_tenant_id ON tenant_acmecorp.agent_deployments(tenant_id);
CREATE INDEX idx_agent_deployments_subscription_id ON tenant_acmecorp.agent_deployments(subscription_id);
CREATE INDEX idx_agent_deployments_platform_agent_id ON tenant_acmecorp.agent_deployments(platform_agent_id);
CREATE INDEX idx_agent_deployments_deployment_status ON tenant_acmecorp.agent_deployments(deployment_status);
CREATE INDEX idx_agent_deployments_health_status ON tenant_acmecorp.agent_deployments(health_status);
CREATE INDEX idx_agent_deployments_environment ON tenant_acmecorp.agent_deployments(environment);

CREATE INDEX idx_digital_worker_deployments_digital_worker_id ON tenant_acmecorp.digital_worker_deployments(digital_worker_id);
CREATE INDEX idx_digital_worker_deployments_deployment_status ON tenant_acmecorp.digital_worker_deployments(deployment_status);
CREATE INDEX idx_digital_worker_deployments_health_status ON tenant_acmecorp.digital_worker_deployments(health_status);
CREATE INDEX idx_digital_worker_deployments_environment_name ON tenant_acmecorp.digital_worker_deployments(environment_name);

-- Indexes for consolidated critical fields
CREATE INDEX idx_agent_deployments_approval_status ON tenant_acmecorp.agent_deployments(approval_status);
CREATE INDEX idx_agent_deployments_security_scan_status ON tenant_acmecorp.agent_deployments(security_scan_status);

-- Add comments for documentation
COMMENT ON TABLE tenant_acmecorp.agent_deployments IS 'Tenant-specific agent deployments and their configurations';
COMMENT ON TABLE tenant_acmecorp.digital_worker_deployments IS 'Tenant-specific digital worker deployments';
