-- Tenant Schema - Integrations Related Tables
-- This script creates tenant-specific tables for integration management
-- Replace 'tenant_acmecorp' with actual tenant schema name

-- Create tenant_integrations table
CREATE TABLE tenant_acmecorp.tenant_integrations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES platform_core.tenants(id),
    integration_template_id UUID, -- References platform integration template
    template_version_id UUID, -- References template version
    instance_name VARCHAR(100) NOT NULL,
    environment VARCHAR(20) DEFAULT 'production',
    development_status VARCHAR(20) DEFAULT 'pending',
    development_started_at TIMESTAMP WITH TIME ZONE,
    development_completed_at TIMESTAMP WITH TIME ZONE,
    development_notes TEXT,
    development_test_results JSONB,
    staging_status VARCHAR(20) DEFAULT 'pending',
    staging_deployed_at TIMESTAMP WITH TIME ZONE,
    staging_completed_at TIMESTAMP WITH TIME ZONE,
    staging_validation_results JSONB,
    staging_performance_metrics JSONB,
    production_status VARCHAR(20) DEFAULT 'inactive',
    production_deployed_at TIMESTAMP WITH TIME ZONE,
    production_last_health_check TIMESTAMP WITH TIME ZONE,
    production_performance_metrics JSONB,
    production_uptime_percentage DECIMAL(5,2),
    support_access_active BOOLEAN DEFAULT FALSE,
    support_access_granted_at TIMESTAMP WITH TIME ZONE,
    support_access_expires_at TIMESTAMP WITH TIME ZONE,
    support_access_granted_by UUID, -- References tenant user table
    support_session_notes TEXT,
    update_status VARCHAR(20) DEFAULT 'no_updates',
    pending_update_version_id UUID, -- References template version
    last_update_check TIMESTAMP WITH TIME ZONE,
    last_successful_update TIMESTAMP WITH TIME ZONE,
    update_failure_reason TEXT,
    credential_type VARCHAR(30),
    credential_storage_location VARCHAR(30),
    credential_reference_id VARCHAR(200),
    credential_last_rotated TIMESTAMP WITH TIME ZONE,
    credential_expires_at TIMESTAMP WITH TIME ZONE,
    configuration_source VARCHAR(30) DEFAULT 'template_default',
    customer_config_overrides JSONB,
    environment_config_overrides JSONB,
    resolved_configuration JSONB,
    configuration_last_resolved TIMESTAMP WITH TIME ZONE,
    external_system_endpoint VARCHAR(500),
    external_system_version VARCHAR(50),
    external_system_health_check_url VARCHAR(500),
    api_rate_limits JSONB,
    mcp_server_id UUID, -- References MCP server if applicable
    mcp_session_active BOOLEAN DEFAULT FALSE,
    mcp_last_capability_check TIMESTAMP WITH TIME ZONE,
    mcp_available_tools TEXT[],
    circuit_breaker_status VARCHAR(20) DEFAULT 'closed',
    circuit_breaker_last_opened TIMESTAMP WITH TIME ZONE,
    retry_policy_overrides JSONB,
    failure_count_24h INTEGER DEFAULT 0,
    last_successful_call TIMESTAMP WITH TIME ZONE,
    total_calls_count BIGINT DEFAULT 0,
    successful_calls_count BIGINT DEFAULT 0,
    average_response_time_ms DECIMAL(8,2),
    data_transferred_mb DECIMAL(12,2),
    cost_this_month DECIMAL(10,2),
    -- Consolidated Critical Fields
    approval_status VARCHAR(50) DEFAULT 'pending' CHECK (approval_status IN ('pending', 'approved', 'rejected', 'auto_approved')),
    compliance_requirements JSONB,
    security_classification VARCHAR(50) DEFAULT 'confidential' CHECK (security_classification IN ('public', 'internal', 'confidential', 'restricted')),
    created_by UUID, -- References tenant user table
    managed_by UUID, -- References tenant user table
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create integration_configurations table
CREATE TABLE tenant_acmecorp.integration_configurations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    template_version_id UUID, -- References template version
    config_key VARCHAR(200) NOT NULL,
    config_category VARCHAR(50),
    resolution_strategy VARCHAR(30) DEFAULT 'static',
    static_value JSONB,
    dynamic_reference VARCHAR(200),
    dynamic_fallback JSONB,
    environment_key VARCHAR(200),
    allows_customer_override BOOLEAN DEFAULT TRUE,
    override_validation_schema JSONB,
    override_impact_level VARCHAR(20) DEFAULT 'low',
    is_mcp_specific BOOLEAN DEFAULT FALSE,
    mcp_tool_name VARCHAR(100),
    mcp_capability_requirement VARCHAR(100),
    description TEXT,
    impact_description TEXT,
    change_requires_restart BOOLEAN DEFAULT FALSE,
    created_by UUID, -- References tenant user table
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create integration_credentials table
CREATE TABLE tenant_acmecorp.integration_credentials (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES platform_core.tenants(id),
    tenant_integration_id UUID NOT NULL REFERENCES tenant_acmecorp.tenant_integrations(id),
    credential_type VARCHAR(30) NOT NULL,
    credential_name VARCHAR(100) NOT NULL,
    credential_storage_location VARCHAR(30) DEFAULT 'tenant_vault',
    credential_reference_id VARCHAR(200),
    credential_encrypted_data JSONB,
    credential_last_rotated TIMESTAMP WITH TIME ZONE,
    credential_expires_at TIMESTAMP WITH TIME ZONE,
    credential_status VARCHAR(20) DEFAULT 'active',
    access_level VARCHAR(30) DEFAULT 'read_write',
    -- Consolidated Critical Fields
    approval_status VARCHAR(50) DEFAULT 'pending' CHECK (approval_status IN ('pending', 'approved', 'rejected', 'auto_approved')),
    security_classification VARCHAR(50) DEFAULT 'restricted' CHECK (security_classification IN ('public', 'internal', 'confidential', 'restricted')),
    created_by UUID, -- References tenant user table
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create indexes for better performance
CREATE INDEX idx_tenant_integrations_tenant_id ON tenant_acmecorp.tenant_integrations(tenant_id);
CREATE INDEX idx_tenant_integrations_template_id ON tenant_acmecorp.tenant_integrations(integration_template_id);
CREATE INDEX idx_tenant_integrations_environment ON tenant_acmecorp.tenant_integrations(environment);
CREATE INDEX idx_tenant_integrations_production_status ON tenant_acmecorp.tenant_integrations(production_status);
CREATE INDEX idx_tenant_integrations_circuit_breaker_status ON tenant_acmecorp.tenant_integrations(circuit_breaker_status);

CREATE INDEX idx_integration_configurations_template_version_id ON tenant_acmecorp.integration_configurations(template_version_id);
CREATE INDEX idx_integration_configurations_config_key ON tenant_acmecorp.integration_configurations(config_key);
CREATE INDEX idx_integration_configurations_category ON tenant_acmecorp.integration_configurations(config_category);

CREATE INDEX idx_integration_credentials_tenant_id ON tenant_acmecorp.integration_credentials(tenant_id);
CREATE INDEX idx_integration_credentials_integration_id ON tenant_acmecorp.integration_credentials(tenant_integration_id);
CREATE INDEX idx_integration_credentials_type ON tenant_acmecorp.integration_credentials(credential_type);
CREATE INDEX idx_integration_credentials_status ON tenant_acmecorp.integration_credentials(credential_status);

-- Indexes for consolidated critical fields
CREATE INDEX idx_tenant_integrations_approval_status ON tenant_acmecorp.tenant_integrations(approval_status);
CREATE INDEX idx_tenant_integrations_security_classification ON tenant_acmecorp.tenant_integrations(security_classification);
CREATE INDEX idx_integration_credentials_approval_status ON tenant_acmecorp.integration_credentials(approval_status);
CREATE INDEX idx_integration_credentials_security_classification ON tenant_acmecorp.integration_credentials(security_classification);

-- Add comments for documentation
COMMENT ON TABLE tenant_acmecorp.tenant_integrations IS 'Tenant-specific integration instances and their lifecycle management';
COMMENT ON TABLE tenant_acmecorp.integration_configurations IS 'Configuration management for tenant integrations';
COMMENT ON TABLE tenant_acmecorp.integration_credentials IS 'Credential management for tenant integrations';
