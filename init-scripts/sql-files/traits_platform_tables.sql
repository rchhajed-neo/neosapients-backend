-- Platform Core Schema - Traits Related Tables
-- This script creates the platform-level tables for trait management

-- Create traits table
CREATE TABLE platform_core.traits (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) UNIQUE NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    category VARCHAR(50),
    trait_type VARCHAR(30) DEFAULT 'behavioral',
    implementation_methods TEXT[],
    target_layer VARCHAR(20),
    has_configuration BOOLEAN DEFAULT FALSE,
    configuration_schema JSONB,
    default_configuration JSONB,
    description TEXT,
    documentation_url VARCHAR(500),
    is_active BOOLEAN DEFAULT TRUE,
    created_by UUID REFERENCES platform_core.employees(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create trait_versions table
CREATE TABLE platform_core.trait_versions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    trait_id UUID NOT NULL REFERENCES platform_core.traits(id) ON DELETE CASCADE,
    version_number VARCHAR(20) NOT NULL,
    version_tag VARCHAR(50),
    is_current_version BOOLEAN DEFAULT FALSE,
    implementation_package_url VARCHAR(500),
    implementation_checksum VARCHAR(128),
    configuration_schema JSONB,
    breaking_changes_from_previous BOOLEAN DEFAULT FALSE,
    release_date TIMESTAMP WITH TIME ZONE,
    deprecation_date TIMESTAMP WITH TIME ZONE,
    released_by UUID REFERENCES platform_core.employees(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(trait_id, version_number)
);

-- Create trait_configuration_templates table
CREATE TABLE platform_core.trait_configuration_templates (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    trait_id UUID NOT NULL REFERENCES platform_core.traits(id) ON DELETE CASCADE,
    template_name VARCHAR(100) NOT NULL,
    configuration_data JSONB NOT NULL,
    description TEXT,
    usage_instructions TEXT,
    is_default BOOLEAN DEFAULT FALSE,
    created_by UUID REFERENCES platform_core.employees(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create trait_dependencies table
CREATE TABLE platform_core.trait_dependencies (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source_trait_id UUID NOT NULL REFERENCES platform_core.traits(id) ON DELETE CASCADE,
    target_trait_id UUID NOT NULL REFERENCES platform_core.traits(id) ON DELETE CASCADE,
    dependency_type VARCHAR(30) NOT NULL,
    relationship_strength VARCHAR(20) DEFAULT 'required',
    source_min_version VARCHAR(20),
    source_max_version VARCHAR(20),
    target_min_version VARCHAR(20),
    target_max_version VARCHAR(20),
    validation_error_message TEXT,
    description TEXT,
    rationale TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    is_enforced BOOLEAN DEFAULT TRUE,
    created_by UUID REFERENCES platform_core.employees(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(source_trait_id, target_trait_id)
);

-- Create indexes for better performance
CREATE INDEX idx_traits_category ON platform_core.traits(category);
CREATE INDEX idx_traits_trait_type ON platform_core.traits(trait_type);
CREATE INDEX idx_traits_is_active ON platform_core.traits(is_active);
CREATE INDEX idx_traits_created_by ON platform_core.traits(created_by);

CREATE INDEX idx_trait_versions_trait_id ON platform_core.trait_versions(trait_id);
CREATE INDEX idx_trait_versions_is_current ON platform_core.trait_versions(is_current_version);
CREATE INDEX idx_trait_versions_version_tag ON platform_core.trait_versions(version_tag);

CREATE INDEX idx_trait_configuration_templates_trait_id ON platform_core.trait_configuration_templates(trait_id);
CREATE INDEX idx_trait_configuration_templates_is_default ON platform_core.trait_configuration_templates(is_default);

CREATE INDEX idx_trait_dependencies_source_trait_id ON platform_core.trait_dependencies(source_trait_id);
CREATE INDEX idx_trait_dependencies_target_trait_id ON platform_core.trait_dependencies(target_trait_id);
CREATE INDEX idx_trait_dependencies_is_active ON platform_core.trait_dependencies(is_active);

-- Add comments for documentation
COMMENT ON TABLE platform_core.traits IS 'Core trait definitions and metadata';
COMMENT ON TABLE platform_core.trait_versions IS 'Versioned trait implementations';
COMMENT ON TABLE platform_core.trait_configuration_templates IS 'Predefined configuration templates for traits';
COMMENT ON TABLE platform_core.trait_dependencies IS 'Dependency relationships between traits';
