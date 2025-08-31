-- Tenant Schema - Agent Related Tables
-- This script creates tenant-specific tables for agent management
-- Replace 'tenant_acmecorp' with actual tenant schema name

-- Create agent_instances table
CREATE TABLE tenant_acmecorp.agent_instances (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deployment_id UUID NOT NULL, -- References tenant deployment table
    tenant_id UUID NOT NULL REFERENCES platform_core.tenants(id),
    instance_name VARCHAR(255) NOT NULL,
    instance_type VARCHAR(50) DEFAULT 'primary',
    runtime_status VARCHAR(50) DEFAULT 'stopped',
    process_id VARCHAR(100),
    container_id VARCHAR(100),
    host_server VARCHAR(255),
    current_cpu_usage DECIMAL(5,2),
    current_memory_usage INTEGER, -- MB
    network_io JSONB,
    disk_io JSONB,
    request_count BIGINT DEFAULT 0,
    error_count BIGINT DEFAULT 0,
    average_response_time DECIMAL(8,3),
    last_request_at TIMESTAMP WITH TIME ZONE,
    health_score DECIMAL(3,2),
    last_health_check TIMESTAMP WITH TIME ZONE,
    health_check_details JSONB,
    started_at TIMESTAMP WITH TIME ZONE,
    last_restart TIMESTAMP WITH TIME ZONE,
    restart_count INTEGER DEFAULT 0,
    uptime_seconds INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create agent_customizations table
CREATE TABLE tenant_acmecorp.agent_customizations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deployment_id UUID NOT NULL, -- References tenant deployment table
    tenant_id UUID NOT NULL REFERENCES platform_core.tenants(id),
    customization_type VARCHAR(50) NOT NULL,
    customization_name VARCHAR(255) NOT NULL,
    description TEXT,
    customization_data JSONB NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    priority INTEGER DEFAULT 100,
    allowed_values JSONB,
    validation_rules JSONB,
    version VARCHAR(20) DEFAULT '1.0.0',
    previous_version VARCHAR(20),
    change_log TEXT,
    approval_status VARCHAR(50) DEFAULT 'pending',
    approved_by UUID, -- References tenant user table
    deployed_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID, -- References tenant user table
    updated_by UUID -- References tenant user table
);

-- Create indexes for better performance
CREATE INDEX idx_agent_instances_deployment_id ON tenant_acmecorp.agent_instances(deployment_id);
CREATE INDEX idx_agent_instances_tenant_id ON tenant_acmecorp.agent_instances(tenant_id);
CREATE INDEX idx_agent_instances_runtime_status ON tenant_acmecorp.agent_instances(runtime_status);
CREATE INDEX idx_agent_instances_instance_type ON tenant_acmecorp.agent_instances(instance_type);

CREATE INDEX idx_agent_customizations_deployment_id ON tenant_acmecorp.agent_customizations(deployment_id);
CREATE INDEX idx_agent_customizations_tenant_id ON tenant_acmecorp.agent_customizations(tenant_id);
CREATE INDEX idx_agent_customizations_type ON tenant_acmecorp.agent_customizations(customization_type);
CREATE INDEX idx_agent_customizations_is_active ON tenant_acmecorp.agent_customizations(is_active);
CREATE INDEX idx_agent_customizations_approval_status ON tenant_acmecorp.agent_customizations(approval_status);

-- Add comments for documentation
COMMENT ON TABLE tenant_acmecorp.agent_instances IS 'Runtime instances of deployed agents for this tenant';
COMMENT ON TABLE tenant_acmecorp.agent_customizations IS 'Tenant-specific customizations applied to agent deployments';
