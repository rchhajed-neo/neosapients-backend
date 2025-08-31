-- Platform Core Schema - Deployments Related Tables
-- This script creates the platform-level tables for deployment management

-- Create environments table
CREATE TABLE platform_core.environments (
    environment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    environment_name VARCHAR(100) UNIQUE NOT NULL,
    environment_type VARCHAR(20) NOT NULL,
    isolation_level VARCHAR(20) DEFAULT 'shared',
    cpu_cores INTEGER,
    memory_gb INTEGER,
    storage_gb INTEGER,
    region VARCHAR(50),
    status VARCHAR(20) DEFAULT 'active',
    compliance_level VARCHAR(50),
    audit_enabled BOOLEAN DEFAULT FALSE,
    description TEXT,
    -- Consolidated Critical Fields
    approval_status VARCHAR(50) DEFAULT 'pending' CHECK (approval_status IN ('pending', 'approved', 'rejected', 'auto_approved')),
    compliance_requirements JSONB,
    security_classification VARCHAR(50) DEFAULT 'confidential' CHECK (security_classification IN ('public', 'internal', 'confidential', 'restricted')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID REFERENCES platform_core.employees(id),
    last_updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create deployment_pipelines table
CREATE TABLE platform_core.deployment_pipelines (
    pipeline_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pipeline_name VARCHAR(200) NOT NULL,
    tenant_id UUID REFERENCES platform_core.tenants(id),
    source_environment_id UUID REFERENCES platform_core.environments(environment_id),
    target_environment_id UUID REFERENCES platform_core.environments(environment_id),
    approval_required BOOLEAN DEFAULT FALSE,
    testing_required BOOLEAN DEFAULT TRUE,
    minimum_test_coverage DECIMAL(3,2),
    performance_threshold JSONB,
    status VARCHAR(20) DEFAULT 'active',
    is_default BOOLEAN DEFAULT FALSE,
    description TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID REFERENCES platform_core.employees(id),
    last_updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create deployment_history table
CREATE TABLE platform_core.deployment_history (
    deployment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pipeline_id UUID REFERENCES platform_core.deployment_pipelines(pipeline_id),
    target_type VARCHAR(20) NOT NULL,
    target_id UUID NOT NULL,
    target_version VARCHAR(50),
    target_name VARCHAR(200),
    environment_id UUID REFERENCES platform_core.environments(environment_id),
    tenant_id UUID REFERENCES platform_core.tenants(id),
    deployment_status VARCHAR(20) DEFAULT 'pending',
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    started_by UUID REFERENCES platform_core.employees(id),
    deployment_config JSONB,
    deployment_logs TEXT,
    error_details TEXT,
    success_details TEXT,
    is_rollback BOOLEAN DEFAULT FALSE,
    rolled_back_from UUID REFERENCES platform_core.deployment_history(deployment_id),
    rollback_reason TEXT,
    deployment_duration_ms INTEGER,
    health_check_passed BOOLEAN DEFAULT FALSE,
    -- Consolidated Critical Fields
    approval_status VARCHAR(50) DEFAULT 'pending' CHECK (approval_status IN ('pending', 'approved', 'rejected', 'auto_approved')),
    security_scan_status VARCHAR(50) DEFAULT 'pending' CHECK (security_scan_status IN ('pending', 'passed', 'failed', 'requires_review'))
);

-- Create environment_resources table
CREATE TABLE platform_core.environment_resources (
    resource_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    environment_id UUID NOT NULL REFERENCES platform_core.environments(environment_id),
    tenant_id UUID REFERENCES platform_core.tenants(id),
    allocated_cpu_cores DECIMAL(4,2),
    allocated_memory_gb DECIMAL(6,2),
    allocated_storage_gb INTEGER,
    current_cpu_usage DECIMAL(4,2),
    current_memory_usage DECIMAL(6,2),
    current_storage_usage INTEGER,
    estimated_monthly_cost DECIMAL(10,2),
    last_monitored_at TIMESTAMP WITH TIME ZONE,
    resource_status VARCHAR(20) DEFAULT 'healthy',
    -- Consolidated Critical Fields
    resource_quota_config JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create deployment_approvals table
CREATE TABLE platform_core.deployment_approvals (
    approval_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deployment_id UUID NOT NULL REFERENCES platform_core.deployment_history(deployment_id),
    required_approver_role VARCHAR(100),
    approver_id UUID REFERENCES platform_core.employees(id),
    approval_status VARCHAR(20) DEFAULT 'pending',
    approval_notes TEXT,
    approved_at TIMESTAMP WITH TIME ZONE,
    business_justification TEXT,
    risk_level VARCHAR(20),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    expires_at TIMESTAMP WITH TIME ZONE
);

-- Create indexes for better performance
CREATE INDEX idx_environments_type ON platform_core.environments(environment_type);
CREATE INDEX idx_environments_status ON platform_core.environments(status);
CREATE INDEX idx_environments_region ON platform_core.environments(region);

CREATE INDEX idx_deployment_pipelines_tenant_id ON platform_core.deployment_pipelines(tenant_id);
CREATE INDEX idx_deployment_pipelines_status ON platform_core.deployment_pipelines(status);
CREATE INDEX idx_deployment_pipelines_is_default ON platform_core.deployment_pipelines(is_default);

CREATE INDEX idx_deployment_history_pipeline_id ON platform_core.deployment_history(pipeline_id);
CREATE INDEX idx_deployment_history_tenant_id ON platform_core.deployment_history(tenant_id);
CREATE INDEX idx_deployment_history_status ON platform_core.deployment_history(deployment_status);
CREATE INDEX idx_deployment_history_target_type ON platform_core.deployment_history(target_type);
CREATE INDEX idx_deployment_history_started_at ON platform_core.deployment_history(started_at);

CREATE INDEX idx_environment_resources_environment_id ON platform_core.environment_resources(environment_id);
CREATE INDEX idx_environment_resources_tenant_id ON platform_core.environment_resources(tenant_id);
CREATE INDEX idx_environment_resources_status ON platform_core.environment_resources(resource_status);

CREATE INDEX idx_deployment_approvals_deployment_id ON platform_core.deployment_approvals(deployment_id);
CREATE INDEX idx_deployment_approvals_status ON platform_core.deployment_approvals(approval_status);
CREATE INDEX idx_deployment_approvals_approver_id ON platform_core.deployment_approvals(approver_id);

-- Indexes for consolidated critical fields
CREATE INDEX idx_environments_approval_status ON platform_core.environments(approval_status);
CREATE INDEX idx_environments_security_classification ON platform_core.environments(security_classification);
CREATE INDEX idx_deployment_history_approval_status ON platform_core.deployment_history(approval_status);
CREATE INDEX idx_deployment_history_security_scan_status ON platform_core.deployment_history(security_scan_status);

-- Add comments for documentation
COMMENT ON TABLE platform_core.environments IS 'Deployment environments and their configurations';
COMMENT ON TABLE platform_core.deployment_pipelines IS 'Deployment pipeline definitions and configurations';
COMMENT ON TABLE platform_core.deployment_history IS 'Historical record of all deployments';
COMMENT ON TABLE platform_core.environment_resources IS 'Resource allocation and usage tracking for environments';
COMMENT ON TABLE platform_core.deployment_approvals IS 'Approval workflow for deployments requiring authorization';
