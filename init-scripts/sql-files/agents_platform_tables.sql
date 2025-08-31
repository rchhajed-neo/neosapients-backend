-- Platform Core Schema - Agent Related Tables
-- This script creates the platform-level tables for agent management

-- Create agents table
CREATE TABLE platform_core.agents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    agent_type VARCHAR(50) DEFAULT 'standard',
    is_custom_agent BOOLEAN DEFAULT FALSE,
    custom_for_tenant UUID REFERENCES platform_core.tenants(id),
    category VARCHAR(100),
    industry VARCHAR(100),
    use_case VARCHAR(255),
    source_template_id UUID,
    template_version VARCHAR(20),
    is_template_derived BOOLEAN DEFAULT FALSE,
    status VARCHAR(50) DEFAULT 'active',
    visibility VARCHAR(50) DEFAULT 'public',
    current_version_id UUID,
    latest_version VARCHAR(20),
    is_marketplace_ready BOOLEAN DEFAULT FALSE,
    pricing_model VARCHAR(50),
    base_price DECIMAL(10,2),
    average_rating DECIMAL(3,2),
    total_deployments INTEGER DEFAULT 0,
    performance_score DECIMAL(3,2),
    tags JSONB,
    metadata JSONB,
    -- Consolidated Critical Fields
    approval_status VARCHAR(50) DEFAULT 'pending' CHECK (approval_status IN ('pending', 'approved', 'rejected', 'auto_approved')),
    compliance_requirements JSONB,
    security_classification VARCHAR(50) DEFAULT 'internal' CHECK (security_classification IN ('public', 'internal', 'confidential', 'restricted')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID REFERENCES platform_core.employees(id),
    updated_by UUID REFERENCES platform_core.employees(id)
);

-- Create agent_versions table
CREATE TABLE platform_core.agent_versions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    agent_id UUID NOT NULL REFERENCES platform_core.agents(id) ON DELETE CASCADE,
    version VARCHAR(20) NOT NULL,
    version_name VARCHAR(255),
    description TEXT,
    changelog TEXT,
    version_type VARCHAR(50),
    status VARCHAR(50) DEFAULT 'active',
    is_current BOOLEAN DEFAULT FALSE,
    agent_configuration JSONB,
    trait_composition JSONB,
    template_overrides JSONB,
    inherited_config JSONB,
    performance_metrics JSONB,
    quality_score DECIMAL(3,2),
    test_results JSONB,
    security_scan JSONB,
    deployment_ready BOOLEAN DEFAULT FALSE,
    deployment_config JSONB,
    resource_requirements JSONB,
    parent_version_id UUID REFERENCES platform_core.agent_versions(id),
    branched_from_id UUID REFERENCES platform_core.agent_versions(id),
    release_notes TEXT,
    release_date TIMESTAMP WITH TIME ZONE,
    end_of_life_date TIMESTAMP WITH TIME ZONE,
    -- Consolidated Critical Fields
    approval_status VARCHAR(50) DEFAULT 'pending' CHECK (approval_status IN ('pending', 'approved', 'rejected', 'auto_approved')),
    security_scan_status VARCHAR(50) DEFAULT 'pending' CHECK (security_scan_status IN ('pending', 'passed', 'failed', 'requires_review')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID REFERENCES platform_core.employees(id),
    updated_by UUID REFERENCES platform_core.employees(id),
    UNIQUE(agent_id, version)
);

-- Create agent_traits table
CREATE TABLE platform_core.agent_traits (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    agent_version_id UUID NOT NULL REFERENCES platform_core.agent_versions(id) ON DELETE CASCADE,
    trait_id VARCHAR(255) NOT NULL,
    trait_version VARCHAR(20),
    trait_name VARCHAR(255),
    trait_category VARCHAR(100),
    configuration JSONB,
    is_required BOOLEAN DEFAULT FALSE,
    execution_priority INTEGER DEFAULT 50,
    config_source VARCHAR(50) DEFAULT 'platform',
    overrides JSONB,
    performance_impact VARCHAR(50),
    resource_cost DECIMAL(5,2) DEFAULT 1.0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID REFERENCES platform_core.employees(id)
);

-- Create agent_templates table
CREATE TABLE platform_core.agent_templates (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    category VARCHAR(100),
    industry VARCHAR(100),
    use_case VARCHAR(255),
    complexity_level VARCHAR(50),
    template_config JSONB,
    default_traits JSONB,
    required_traits JSONB,
    optional_traits JSONB,
    configurable_params JSONB,
    version VARCHAR(20) DEFAULT '1.0.0',
    is_public BOOLEAN DEFAULT TRUE,
    target_tenant_types JSONB,
    usage_count INTEGER DEFAULT 0,
    average_rating DECIMAL(3,2),
    performance_benchmark JSONB,
    estimated_cost DECIMAL(8,2),
    documentation TEXT,
    setup_instructions TEXT,
    use_case_examples JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID REFERENCES platform_core.employees(id),
    updated_by UUID REFERENCES platform_core.employees(id)
);

-- Create agent_marketplace table
CREATE TABLE platform_core.agent_marketplace (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    agent_id UUID NOT NULL REFERENCES platform_core.agents(id) ON DELETE CASCADE,
    listing_title VARCHAR(255) NOT NULL,
    short_description VARCHAR(500),
    long_description TEXT,
    listing_status VARCHAR(50) DEFAULT 'active',
    is_featured BOOLEAN DEFAULT FALSE,
    is_recommended BOOLEAN DEFAULT FALSE,
    target_industries JSONB,
    target_company_sizes JSONB,
    minimum_tier VARCHAR(50),
    screenshots JSONB,
    demo_video_url TEXT,
    documentation_url TEXT,
    support_url TEXT,
    pricing_tier VARCHAR(50),
    base_monthly_price DECIMAL(10,2),
    usage_based_pricing JSONB,
    trial_period_days INTEGER DEFAULT 14,
    estimated_setup_time INTEGER,
    resource_requirements JSONB,
    integration_requirements JSONB,
    tags JSONB,
    keywords JSONB,
    category_path VARCHAR(255),
    view_count INTEGER DEFAULT 0,
    trial_count INTEGER DEFAULT 0,
    subscription_count INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    published_at TIMESTAMP WITH TIME ZONE,
    created_by UUID REFERENCES platform_core.employees(id),
    updated_by UUID REFERENCES platform_core.employees(id)
);

-- Create tenant_agent_subscriptions table
CREATE TABLE platform_core.tenant_agent_subscriptions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES platform_core.tenants(id) ON DELETE CASCADE,
    agent_id UUID NOT NULL REFERENCES platform_core.agents(id) ON DELETE CASCADE,
    subscription_type VARCHAR(50) DEFAULT 'standard',
    subscription_status VARCHAR(50) DEFAULT 'active',
    agent_version VARCHAR(20),
    start_date TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    end_date TIMESTAMP WITH TIME ZONE,
    trial_end_date TIMESTAMP WITH TIME ZONE,
    auto_renew BOOLEAN DEFAULT TRUE,
    monthly_price DECIMAL(10,2),
    usage_limits JSONB,
    billing_cycle VARCHAR(50) DEFAULT 'monthly',
    deployment_approved BOOLEAN DEFAULT FALSE,
    max_deployments INTEGER DEFAULT 1,
    current_deployments INTEGER DEFAULT 0,
    customization_level VARCHAR(50) DEFAULT 'basic',
    custom_traits_allowed BOOLEAN DEFAULT FALSE,
    config_override_allowed BOOLEAN DEFAULT TRUE,
    support_level VARCHAR(50) DEFAULT 'standard',
    sla_response_hours INTEGER DEFAULT 24,
    dedicated_support BOOLEAN DEFAULT FALSE,
    total_usage_hours DECIMAL(10,2) DEFAULT 0,
    last_deployment TIMESTAMP WITH TIME ZONE,
    usage_statistics JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID REFERENCES platform_core.employees(id),
    updated_by UUID REFERENCES platform_core.employees(id),
    UNIQUE(tenant_id, agent_id)
);

-- Create agent_pricing table
CREATE TABLE platform_core.agent_pricing (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    agent_id UUID NOT NULL REFERENCES platform_core.agents(id) ON DELETE CASCADE,
    pricing_model_name VARCHAR(100) NOT NULL,
    pricing_type VARCHAR(50) NOT NULL,
    base_price DECIMAL(10,2),
    currency CHAR(3) DEFAULT 'USD',
    billing_frequency VARCHAR(50) DEFAULT 'monthly',
    usage_unit VARCHAR(50),
    price_per_unit DECIMAL(8,4),
    included_units INTEGER,
    overage_price DECIMAL(8,4),
    tier_name VARCHAR(50),
    user_limit INTEGER,
    deployment_limit INTEGER,
    feature_limits JSONB,
    volume_discounts JSONB,
    promotional_price DECIMAL(10,2),
    promotion_end_date TIMESTAMP WITH TIME ZONE,
    trial_period_days INTEGER DEFAULT 14,
    setup_fee DECIMAL(10,2),
    cancellation_fee DECIMAL(10,2),
    is_active BOOLEAN DEFAULT TRUE,
    effective_date TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    end_date TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_by UUID REFERENCES platform_core.employees(id)
);

-- Create indexes for better performance
CREATE INDEX idx_agents_status ON platform_core.agents(status);
CREATE INDEX idx_agents_category ON platform_core.agents(category);
CREATE INDEX idx_agents_industry ON platform_core.agents(industry);
CREATE INDEX idx_agents_visibility ON platform_core.agents(visibility);
CREATE INDEX idx_agents_created_by ON platform_core.agents(created_by);

CREATE INDEX idx_agent_versions_agent_id ON platform_core.agent_versions(agent_id);
CREATE INDEX idx_agent_versions_status ON platform_core.agent_versions(status);
CREATE INDEX idx_agent_versions_is_current ON platform_core.agent_versions(is_current);

CREATE INDEX idx_agent_traits_agent_version_id ON platform_core.agent_traits(agent_version_id);
CREATE INDEX idx_agent_traits_trait_id ON platform_core.agent_traits(trait_id);

CREATE INDEX idx_agent_templates_category ON platform_core.agent_templates(category);
CREATE INDEX idx_agent_templates_industry ON platform_core.agent_templates(industry);
CREATE INDEX idx_agent_templates_is_public ON platform_core.agent_templates(is_public);

CREATE INDEX idx_agent_marketplace_agent_id ON platform_core.agent_marketplace(agent_id);
CREATE INDEX idx_agent_marketplace_status ON platform_core.agent_marketplace(listing_status);
CREATE INDEX idx_agent_marketplace_is_featured ON platform_core.agent_marketplace(is_featured);

CREATE INDEX idx_tenant_agent_subscriptions_tenant_id ON platform_core.tenant_agent_subscriptions(tenant_id);
CREATE INDEX idx_tenant_agent_subscriptions_agent_id ON platform_core.tenant_agent_subscriptions(agent_id);
CREATE INDEX idx_tenant_agent_subscriptions_status ON platform_core.tenant_agent_subscriptions(subscription_status);

CREATE INDEX idx_agent_pricing_agent_id ON platform_core.agent_pricing(agent_id);
CREATE INDEX idx_agent_pricing_is_active ON platform_core.agent_pricing(is_active);

-- Indexes for consolidated critical fields
CREATE INDEX idx_agents_approval_status ON platform_core.agents(approval_status);
CREATE INDEX idx_agents_security_classification ON platform_core.agents(security_classification);
CREATE INDEX idx_agent_versions_approval_status ON platform_core.agent_versions(approval_status);
CREATE INDEX idx_agent_versions_security_scan_status ON platform_core.agent_versions(security_scan_status);

-- Add comments for documentation
COMMENT ON TABLE platform_core.agents IS 'Core agent definitions and metadata';
COMMENT ON TABLE platform_core.agent_versions IS 'Versioned agent configurations and snapshots';
COMMENT ON TABLE platform_core.agent_traits IS 'Trait assignments to agent versions';
COMMENT ON TABLE platform_core.agent_templates IS 'Reusable agent templates for creation';
COMMENT ON TABLE platform_core.agent_marketplace IS 'Marketplace listings for agents';
COMMENT ON TABLE platform_core.tenant_agent_subscriptions IS 'Tenant subscriptions to platform agents';
COMMENT ON TABLE platform_core.agent_pricing IS 'Pricing models and tiers for agents';
