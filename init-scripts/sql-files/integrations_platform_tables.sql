-- Platform Core Schema - Integrations Related Tables
-- This script creates the platform-level tables for integration management

-- Create integration_types table
CREATE TABLE platform_core.integration_types (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    type_name VARCHAR(50) UNIQUE NOT NULL,
    type_slug VARCHAR(50) UNIQUE NOT NULL,
    category VARCHAR(30),
    communication_pattern VARCHAR(30),
    supported_protocols TEXT[],
    default_port INTEGER,
    requires_persistent_connection BOOLEAN DEFAULT FALSE,
    supports_bidirectional BOOLEAN DEFAULT FALSE,
    supported_auth_methods TEXT[],
    requires_credentials BOOLEAN DEFAULT TRUE,
    supports_credential_rotation BOOLEAN DEFAULT FALSE,
    configuration_schema JSONB,
    default_configuration JSONB,
    supports_batch_operations BOOLEAN DEFAULT FALSE,
    supports_real_time BOOLEAN DEFAULT FALSE,
    supports_data_transformation BOOLEAN DEFAULT FALSE,
    max_concurrent_connections INTEGER DEFAULT 10,
    default_retry_policy JSONB,
    default_circuit_breaker_config JSONB,
    default_timeout_seconds INTEGER DEFAULT 30,
    is_active BOOLEAN DEFAULT TRUE,
    is_mcp_based BOOLEAN DEFAULT FALSE,
    created_by UUID REFERENCES platform_core.employees(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create integration_templates table
CREATE TABLE platform_core.integration_templates (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    integration_type_id UUID REFERENCES platform_core.integration_types(id),
    category VARCHAR(50),
    industry_vertical VARCHAR(50),
    complexity_level VARCHAR(20),
    business_processes TEXT[],
    data_transformation_included BOOLEAN DEFAULT FALSE,
    workflow_orchestration_included BOOLEAN DEFAULT FALSE,
    supported_operations TEXT[],
    api_coverage_level VARCHAR(20),
    description TEXT,
    use_cases TEXT[],
    prerequisites TEXT[],
    setup_complexity_hours INTEGER,
    documentation_url VARCHAR(500),
    setup_guide_url VARCHAR(500),
    api_documentation_url VARCHAR(500),
    is_active BOOLEAN DEFAULT TRUE,
    is_featured BOOLEAN DEFAULT FALSE,
    is_public BOOLEAN DEFAULT TRUE,
    total_deployments INTEGER DEFAULT 0,
    success_rate DECIMAL(5,2),
    average_setup_time_hours DECIMAL(4,1),
    created_by UUID REFERENCES platform_core.employees(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create integration_template_versions table
CREATE TABLE platform_core.integration_template_versions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    template_id UUID NOT NULL REFERENCES platform_core.integration_templates(id) ON DELETE CASCADE,
    version_number VARCHAR(20) NOT NULL,
    version_tag VARCHAR(50),
    is_current_version BOOLEAN DEFAULT FALSE,
    git_repository_url VARCHAR(500),
    git_commit_hash VARCHAR(40),
    git_branch VARCHAR(100),
    git_tag VARCHAR(100),
    integration_code_package JSONB,
    data_transformation_rules JSONB,
    business_process_workflows JSONB,
    configuration_strategy JSONB,
    default_configuration JSONB,
    customizable_settings TEXT[],
    protected_settings TEXT[],
    retry_policy_config JSONB,
    circuit_breaker_config JSONB,
    fallback_behavior_config JSONB,
    mcp_protocol_version VARCHAR(10),
    mcp_required_capabilities TEXT[],
    mcp_tool_configurations JSONB,
    mcp_connection_settings JSONB,
    changes_from_previous TEXT,
    breaking_changes BOOLEAN DEFAULT FALSE,
    migration_guide TEXT,
    compatibility_notes TEXT,
    test_results JSONB,
    security_scan_results JSONB,
    performance_benchmarks JSONB,
    release_date TIMESTAMP WITH TIME ZONE,
    deprecation_date TIMESTAMP WITH TIME ZONE,
    end_of_life_date TIMESTAMP WITH TIME ZONE,
    released_by UUID REFERENCES platform_core.employees(id),
    UNIQUE(template_id, version_number)
);

-- Create indexes for better performance
CREATE INDEX idx_integration_types_category ON platform_core.integration_types(category);
CREATE INDEX idx_integration_types_is_active ON platform_core.integration_types(is_active);
CREATE INDEX idx_integration_types_is_mcp_based ON platform_core.integration_types(is_mcp_based);

CREATE INDEX idx_integration_templates_integration_type_id ON platform_core.integration_templates(integration_type_id);
CREATE INDEX idx_integration_templates_category ON platform_core.integration_templates(category);
CREATE INDEX idx_integration_templates_industry_vertical ON platform_core.integration_templates(industry_vertical);
CREATE INDEX idx_integration_templates_is_active ON platform_core.integration_templates(is_active);
CREATE INDEX idx_integration_templates_is_featured ON platform_core.integration_templates(is_featured);
CREATE INDEX idx_integration_templates_is_public ON platform_core.integration_templates(is_public);

CREATE INDEX idx_integration_template_versions_template_id ON platform_core.integration_template_versions(template_id);
CREATE INDEX idx_integration_template_versions_is_current ON platform_core.integration_template_versions(is_current_version);
CREATE INDEX idx_integration_template_versions_version_tag ON platform_core.integration_template_versions(version_tag);

-- Add comments for documentation
COMMENT ON TABLE platform_core.integration_types IS 'Core integration type definitions and capabilities';
COMMENT ON TABLE platform_core.integration_templates IS 'Pre-built integration templates for common use cases';
COMMENT ON TABLE platform_core.integration_template_versions IS 'Versioned integration template implementations';
