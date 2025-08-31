-- Tenant Schema - Configurations Related Tables
-- This script creates tenant-specific tables for configuration management
-- Replace 'tenant_acmecorp' with actual tenant schema name

-- Create agent_configurations table
CREATE TABLE tenant_acmecorp.agent_configurations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deployment_id UUID NOT NULL, -- References tenant agent deployment table
    tenant_id UUID NOT NULL REFERENCES platform_core.tenants(id),
    config_category VARCHAR(100) NOT NULL,
    config_key VARCHAR(255) NOT NULL,
    config_value JSONB NOT NULL,
    config_source VARCHAR(50) DEFAULT 'deployment',
    is_override BOOLEAN DEFAULT FALSE,
    is_sensitive BOOLEAN DEFAULT FALSE,
    validation_schema JSONB,
    allowed_values JSONB,
    min_value DECIMAL,
    max_value DECIMAL,
    previous_value JSONB,
    change_reason TEXT,
    approved_by UUID, -- References tenant user table
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    applied_at TIMESTAMP WITH TIME ZONE,
    created_by UUID -- References tenant user table
);

-- Create environment_configurations table
CREATE TABLE tenant_acmecorp.environment_configurations (
    config_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    environment_name VARCHAR(100) NOT NULL,
    notification_email VARCHAR(255),
    alert_on_failures BOOLEAN DEFAULT TRUE,
    data_retention_days INTEGER DEFAULT 90,
    encryption_required BOOLEAN DEFAULT TRUE,
    custom_variables JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_by UUID -- References tenant user table
);

-- Create indexes for better performance
CREATE INDEX idx_agent_configurations_deployment_id ON tenant_acmecorp.agent_configurations(deployment_id);
CREATE INDEX idx_agent_configurations_tenant_id ON tenant_acmecorp.agent_configurations(tenant_id);
CREATE INDEX idx_agent_configurations_category ON tenant_acmecorp.agent_configurations(config_category);
CREATE INDEX idx_agent_configurations_key ON tenant_acmecorp.agent_configurations(config_key);
CREATE INDEX idx_agent_configurations_is_override ON tenant_acmecorp.agent_configurations(is_override);

CREATE INDEX idx_environment_configurations_environment_name ON tenant_acmecorp.environment_configurations(environment_name);

-- Add comments for documentation
COMMENT ON TABLE tenant_acmecorp.agent_configurations IS 'Tenant-specific agent configuration overrides and customizations';
COMMENT ON TABLE tenant_acmecorp.environment_configurations IS 'Tenant-specific environment configuration settings';
