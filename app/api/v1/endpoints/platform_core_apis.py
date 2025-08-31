"""FastAPI endpoints for platform_core tables"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from uuid import UUID
from decimal import Decimal
from datetime import datetime, date, time
from pydantic import BaseModel

from app.core.database import get_db
from app.models.platform_core_models import (
    Agents, AgentVersions, AgentTemplates, AgentTraits, AgentMarketplace, 
    TenantAgentSubscription, AgentPricing, Employees, Roles, EmployeeRole, 
    Permissions, RolePermission, Tenants, EnvironmentConfigurationValues, 
    EnvironmentResources, Environments, IntegrationTemplateVersions, 
    IntegrationTemplates, IntegrationTypes, TraitConfigurationTemplates, 
    TraitDependencies, TraitVersions, Traits, SchemaMetadata, UserRegistry,
    DeploymentPipelines, AgentConfigurationStrategyOverrides
)
from app.core.auth import get_current_user

class ORMBase(BaseModel):
    model_config = {"from_attributes": True, "arbitrary_types_allowed": True}

router = APIRouter()

# ============================================================================
# RESPONSE MODELS FOR SWAGGER DOCUMENTATION
# ============================================================================

class PaginatedResponse(BaseModel):
    """Standard paginated response model"""
    items: List[Dict[str, Any]]
    total: int
    limit: int
    offset: int
    sort: Dict[str, Optional[str]]
    filters: Dict[str, Any]


class EmployeeResponse(ORMBase):
    """Employee response model"""
    id: UUID
    employee_id: Optional[str]
    email: str
    username: Optional[str]
    first_name: str
    last_name: str
    display_name: Optional[str]
    department: Optional[str]
    job_title: Optional[str]
    status: str
    access_level: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


class RoleResponse(ORMBase):
    """Role response model"""
    id: UUID
    role_name: str
    description: Optional[str]
    is_system_role: bool
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


class PermissionResponse(ORMBase):
    """Permission response model"""
    id: UUID
    permission_name: str
    permission_category: Optional[str]
    description: Optional[str]
    is_dangerous: bool
    created_at: Optional[datetime]


class TenantResponse(ORMBase):
    """Tenant response model"""
    id: UUID
    slug: str
    name: str
    display_name: Optional[str]
    description: Optional[str]
    tenant_type: str
    status: str
    subscription_tier: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


class AgentResponse(ORMBase):
    """Agent response model"""
    id: UUID
    name: str
    slug: str
    description: Optional[str]
    agent_type: Optional[str]
    category: Optional[str]
    status: Optional[str]
    visibility: Optional[str]
    is_marketplace_ready: Optional[bool]
    average_rating: Optional[Decimal]
    total_deployments: Optional[int]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


# AgentMarketplaceResponse is defined later in the file


# ============================================================================
# PYDANTIC SCHEMAS
# ============================================================================

class AgentsResponse(ORMBase):
    """Pydantic schema for platform_core.agents response"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    description: Optional[str]  # text

    agent_type: Optional[str]  # character varying

    is_custom_agent: Optional[bool]  # boolean

    custom_for_tenant: Optional[UUID]  # uuid

    category: Optional[str]  # character varying

    industry: Optional[str]  # character varying

    use_case: Optional[str]  # character varying

    source_template_id: Optional[UUID]  # uuid

    template_version: Optional[str]  # character varying

    is_template_derived: Optional[bool]  # boolean

    status: Optional[str]  # character varying

    visibility: Optional[str]  # character varying

    current_version_id: Optional[UUID]  # uuid

    latest_version: Optional[str]  # character varying

    is_marketplace_ready: Optional[bool]  # boolean

    pricing_model: Optional[str]  # character varying

    base_price: Optional[Decimal]  # numeric

    average_rating: Optional[Decimal]  # numeric

    total_deployments: Optional[int]  # integer

    performance_score: Optional[Decimal]  # numeric

    tags: Optional[Dict]  # jsonb

    agent_metadata: Optional[Dict]  # jsonb

    approval_status: Optional[str]  # character varying

    compliance_requirements: Optional[Dict]  # jsonb

    security_classification: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentsCreate(ORMBase):
    """Pydantic schema for platform_core.agents create"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    description: Optional[str]  # text

    agent_type: Optional[str]  # character varying

    is_custom_agent: Optional[bool]  # boolean

    custom_for_tenant: Optional[UUID]  # uuid

    category: Optional[str]  # character varying

    industry: Optional[str]  # character varying

    use_case: Optional[str]  # character varying

    source_template_id: Optional[UUID]  # uuid

    template_version: Optional[str]  # character varying

    is_template_derived: Optional[bool]  # boolean

    status: Optional[str]  # character varying

    visibility: Optional[str]  # character varying

    current_version_id: Optional[UUID]  # uuid

    latest_version: Optional[str]  # character varying

    is_marketplace_ready: Optional[bool]  # boolean

    pricing_model: Optional[str]  # character varying

    base_price: Optional[Decimal]  # numeric

    average_rating: Optional[Decimal]  # numeric

    total_deployments: Optional[int]  # integer

    performance_score: Optional[Decimal]  # numeric

    tags: Optional[Dict]  # jsonb

    agent_metadata: Optional[Dict]  # jsonb

    approval_status: Optional[str]  # character varying

    compliance_requirements: Optional[Dict]  # jsonb

    security_classification: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentsUpdate(ORMBase):
    """Pydantic schema for platform_core.agents update"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    description: Optional[str]  # text

    agent_type: Optional[str]  # character varying

    is_custom_agent: Optional[bool]  # boolean

    custom_for_tenant: Optional[UUID]  # uuid

    category: Optional[str]  # character varying

    industry: Optional[str]  # character varying

    use_case: Optional[str]  # character varying

    source_template_id: Optional[UUID]  # uuid

    template_version: Optional[str]  # character varying

    is_template_derived: Optional[bool]  # boolean

    status: Optional[str]  # character varying

    visibility: Optional[str]  # character varying

    current_version_id: Optional[UUID]  # uuid

    latest_version: Optional[str]  # character varying

    is_marketplace_ready: Optional[bool]  # boolean

    pricing_model: Optional[str]  # character varying

    base_price: Optional[Decimal]  # numeric

    average_rating: Optional[Decimal]  # numeric

    total_deployments: Optional[int]  # integer

    performance_score: Optional[Decimal]  # numeric

    tags: Optional[Dict]  # jsonb

    agent_metadata: Optional[Dict]  # jsonb

    approval_status: Optional[str]  # character varying

    compliance_requirements: Optional[Dict]  # jsonb

    security_classification: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentVersionsResponse(ORMBase):
    """Pydantic schema for platform_core.agent_versions response"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    version: str  # character varying

    version_name: Optional[str]  # character varying

    description: Optional[str]  # text

    changelog: Optional[str]  # text

    version_type: Optional[str]  # character varying

    status: Optional[str]  # character varying

    is_current: Optional[bool]  # boolean

    agent_configuration: Optional[Dict]  # jsonb

    trait_composition: Optional[Dict]  # jsonb

    template_overrides: Optional[Dict]  # jsonb

    inherited_config: Optional[Dict]  # jsonb

    performance_metrics: Optional[Dict]  # jsonb

    quality_score: Optional[Decimal]  # numeric

    test_results: Optional[Dict]  # jsonb

    security_scan: Optional[Dict]  # jsonb

    deployment_ready: Optional[bool]  # boolean

    deployment_config: Optional[Dict]  # jsonb

    resource_requirements: Optional[Dict]  # jsonb

    parent_version_id: Optional[UUID]  # uuid

    branched_from_id: Optional[UUID]  # uuid

    release_notes: Optional[str]  # text

    release_date: Optional[datetime]  # timestamp with time zone

    end_of_life_date: Optional[datetime]  # timestamp with time zone

    approval_status: Optional[str]  # character varying

    security_scan_status: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentVersionsCreate(ORMBase):
    """Pydantic schema for platform_core.agent_versions create"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    version: str  # character varying

    version_name: Optional[str]  # character varying

    description: Optional[str]  # text

    changelog: Optional[str]  # text

    version_type: Optional[str]  # character varying

    status: Optional[str]  # character varying

    is_current: Optional[bool]  # boolean

    agent_configuration: Optional[Dict]  # jsonb

    trait_composition: Optional[Dict]  # jsonb

    template_overrides: Optional[Dict]  # jsonb

    inherited_config: Optional[Dict]  # jsonb

    performance_metrics: Optional[Dict]  # jsonb

    quality_score: Optional[Decimal]  # numeric

    test_results: Optional[Dict]  # jsonb

    security_scan: Optional[Dict]  # jsonb

    deployment_ready: Optional[bool]  # boolean

    deployment_config: Optional[Dict]  # jsonb

    resource_requirements: Optional[Dict]  # jsonb

    parent_version_id: Optional[UUID]  # uuid

    branched_from_id: Optional[UUID]  # uuid

    release_notes: Optional[str]  # text

    release_date: Optional[datetime]  # timestamp with time zone

    end_of_life_date: Optional[datetime]  # timestamp with time zone

    approval_status: Optional[str]  # character varying

    security_scan_status: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentVersionsUpdate(ORMBase):
    """Pydantic schema for platform_core.agent_versions update"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    version: str  # character varying

    version_name: Optional[str]  # character varying

    description: Optional[str]  # text

    changelog: Optional[str]  # text

    version_type: Optional[str]  # character varying

    status: Optional[str]  # character varying

    is_current: Optional[bool]  # boolean

    agent_configuration: Optional[Dict]  # jsonb

    trait_composition: Optional[Dict]  # jsonb

    template_overrides: Optional[Dict]  # jsonb

    inherited_config: Optional[Dict]  # jsonb

    performance_metrics: Optional[Dict]  # jsonb

    quality_score: Optional[Decimal]  # numeric

    test_results: Optional[Dict]  # jsonb

    security_scan: Optional[Dict]  # jsonb

    deployment_ready: Optional[bool]  # boolean

    deployment_config: Optional[Dict]  # jsonb

    resource_requirements: Optional[Dict]  # jsonb

    parent_version_id: Optional[UUID]  # uuid

    branched_from_id: Optional[UUID]  # uuid

    release_notes: Optional[str]  # text

    release_date: Optional[datetime]  # timestamp with time zone

    end_of_life_date: Optional[datetime]  # timestamp with time zone

    approval_status: Optional[str]  # character varying

    security_scan_status: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentTemplatesResponse(ORMBase):
    """Pydantic schema for platform_core.agent_templates response"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    description: Optional[str]  # text

    category: Optional[str]  # character varying

    industry: Optional[str]  # character varying

    use_case: Optional[str]  # character varying

    complexity_level: Optional[str]  # character varying

    template_config: Optional[Dict]  # jsonb

    default_traits: Optional[Dict]  # jsonb

    required_traits: Optional[Dict]  # jsonb

    optional_traits: Optional[Dict]  # jsonb

    configurable_params: Optional[Dict]  # jsonb

    version: Optional[str]  # character varying

    is_public: Optional[bool]  # boolean

    target_tenant_types: Optional[Dict]  # jsonb

    usage_count: Optional[int]  # integer

    average_rating: Optional[Decimal]  # numeric

    performance_benchmark: Optional[Dict]  # jsonb

    estimated_cost: Optional[Decimal]  # numeric

    documentation: Optional[str]  # text

    setup_instructions: Optional[str]  # text

    use_case_examples: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentTemplatesCreate(ORMBase):
    """Pydantic schema for platform_core.agent_templates create"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    description: Optional[str]  # text

    category: Optional[str]  # character varying

    industry: Optional[str]  # character varying

    use_case: Optional[str]  # character varying

    complexity_level: Optional[str]  # character varying

    template_config: Optional[Dict]  # jsonb

    default_traits: Optional[Dict]  # jsonb

    required_traits: Optional[Dict]  # jsonb

    optional_traits: Optional[Dict]  # jsonb

    configurable_params: Optional[Dict]  # jsonb

    version: Optional[str]  # character varying

    is_public: Optional[bool]  # boolean

    target_tenant_types: Optional[Dict]  # jsonb

    usage_count: Optional[int]  # integer

    average_rating: Optional[Decimal]  # numeric

    performance_benchmark: Optional[Dict]  # jsonb

    estimated_cost: Optional[Decimal]  # numeric

    documentation: Optional[str]  # text

    setup_instructions: Optional[str]  # text

    use_case_examples: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentTemplatesUpdate(ORMBase):
    """Pydantic schema for platform_core.agent_templates update"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    description: Optional[str]  # text

    category: Optional[str]  # character varying

    industry: Optional[str]  # character varying

    use_case: Optional[str]  # character varying

    complexity_level: Optional[str]  # character varying

    template_config: Optional[Dict]  # jsonb

    default_traits: Optional[Dict]  # jsonb

    required_traits: Optional[Dict]  # jsonb

    optional_traits: Optional[Dict]  # jsonb

    configurable_params: Optional[Dict]  # jsonb

    version: Optional[str]  # character varying

    is_public: Optional[bool]  # boolean

    target_tenant_types: Optional[Dict]  # jsonb

    usage_count: Optional[int]  # integer

    average_rating: Optional[Decimal]  # numeric

    performance_benchmark: Optional[Dict]  # jsonb

    estimated_cost: Optional[Decimal]  # numeric

    documentation: Optional[str]  # text

    setup_instructions: Optional[str]  # text

    use_case_examples: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentTraitsResponse(ORMBase):
    """Pydantic schema for platform_core.agent_traits response"""

    id: UUID  # uuid

    agent_version_id: UUID  # uuid

    trait_id: str  # character varying

    trait_version: Optional[str]  # character varying

    trait_name: Optional[str]  # character varying

    trait_category: Optional[str]  # character varying

    configuration: Optional[Dict]  # jsonb

    is_required: Optional[bool]  # boolean

    execution_priority: Optional[int]  # integer

    config_source: Optional[str]  # character varying

    overrides: Optional[Dict]  # jsonb

    performance_impact: Optional[str]  # character varying

    resource_cost: Optional[Decimal]  # numeric

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid


class AgentTraitsCreate(ORMBase):
    """Pydantic schema for platform_core.agent_traits create"""

    id: UUID  # uuid

    agent_version_id: UUID  # uuid

    trait_id: str  # character varying

    trait_version: Optional[str]  # character varying

    trait_name: Optional[str]  # character varying

    trait_category: Optional[str]  # character varying

    configuration: Optional[Dict]  # jsonb

    is_required: Optional[bool]  # boolean

    execution_priority: Optional[int]  # integer

    config_source: Optional[str]  # character varying

    overrides: Optional[Dict]  # jsonb

    performance_impact: Optional[str]  # character varying

    resource_cost: Optional[Decimal]  # numeric

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid


class AgentTraitsUpdate(ORMBase):
    """Pydantic schema for platform_core.agent_traits update"""

    id: UUID  # uuid

    agent_version_id: UUID  # uuid

    trait_id: str  # character varying

    trait_version: Optional[str]  # character varying

    trait_name: Optional[str]  # character varying

    trait_category: Optional[str]  # character varying

    configuration: Optional[Dict]  # jsonb

    is_required: Optional[bool]  # boolean

    execution_priority: Optional[int]  # integer

    config_source: Optional[str]  # character varying

    overrides: Optional[Dict]  # jsonb

    performance_impact: Optional[str]  # character varying

    resource_cost: Optional[Decimal]  # numeric

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid


class AgentMarketplaceResponse(ORMBase):
    """Pydantic schema for platform_core.agent_marketplace response"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    listing_title: str  # character varying

    short_description: Optional[str]  # character varying

    long_description: Optional[str]  # text

    listing_status: Optional[str]  # character varying

    is_featured: Optional[bool]  # boolean

    is_recommended: Optional[bool]  # boolean

    target_industries: Optional[Dict]  # jsonb

    target_company_sizes: Optional[Dict]  # jsonb

    minimum_tier: Optional[str]  # character varying

    screenshots: Optional[Dict]  # jsonb

    demo_video_url: Optional[str]  # text

    documentation_url: Optional[str]  # text

    support_url: Optional[str]  # text

    pricing_tier: Optional[str]  # character varying

    base_monthly_price: Optional[Decimal]  # numeric

    usage_based_pricing: Optional[Dict]  # jsonb

    trial_period_days: Optional[int]  # integer

    estimated_setup_time: Optional[int]  # integer

    resource_requirements: Optional[Dict]  # jsonb

    integration_requirements: Optional[Dict]  # jsonb

    tags: Optional[Dict]  # jsonb

    keywords: Optional[Dict]  # jsonb

    category_path: Optional[str]  # character varying

    view_count: Optional[int]  # integer

    trial_count: Optional[int]  # integer

    subscription_count: Optional[int]  # integer

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    published_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentMarketplaceCreate(ORMBase):
    """Pydantic schema for platform_core.agent_marketplace create"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    listing_title: str  # character varying

    short_description: Optional[str]  # character varying

    long_description: Optional[str]  # text

    listing_status: Optional[str]  # character varying

    is_featured: Optional[bool]  # boolean

    is_recommended: Optional[bool]  # boolean

    target_industries: Optional[Dict]  # jsonb

    target_company_sizes: Optional[Dict]  # jsonb

    minimum_tier: Optional[str]  # character varying

    screenshots: Optional[Dict]  # jsonb

    demo_video_url: Optional[str]  # text

    documentation_url: Optional[str]  # text

    support_url: Optional[str]  # text

    pricing_tier: Optional[str]  # character varying

    base_monthly_price: Optional[Decimal]  # numeric

    usage_based_pricing: Optional[Dict]  # jsonb

    trial_period_days: Optional[int]  # integer

    estimated_setup_time: Optional[int]  # integer

    resource_requirements: Optional[Dict]  # jsonb

    integration_requirements: Optional[Dict]  # jsonb

    tags: Optional[Dict]  # jsonb

    keywords: Optional[Dict]  # jsonb

    category_path: Optional[str]  # character varying

    view_count: Optional[int]  # integer

    trial_count: Optional[int]  # integer

    subscription_count: Optional[int]  # integer

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    published_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class AgentMarketplaceUpdate(ORMBase):
    """Pydantic schema for platform_core.agent_marketplace update"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    listing_title: str  # character varying

    short_description: Optional[str]  # character varying

    long_description: Optional[str]  # text

    listing_status: Optional[str]  # character varying

    is_featured: Optional[bool]  # boolean

    is_recommended: Optional[bool]  # boolean

    target_industries: Optional[Dict]  # jsonb

    target_company_sizes: Optional[Dict]  # jsonb

    minimum_tier: Optional[str]  # character varying

    screenshots: Optional[Dict]  # jsonb

    demo_video_url: Optional[str]  # text

    documentation_url: Optional[str]  # text

    support_url: Optional[str]  # text

    pricing_tier: Optional[str]  # character varying

    base_monthly_price: Optional[Decimal]  # numeric

    usage_based_pricing: Optional[Dict]  # jsonb

    trial_period_days: Optional[int]  # integer

    estimated_setup_time: Optional[int]  # integer

    resource_requirements: Optional[Dict]  # jsonb

    integration_requirements: Optional[Dict]  # jsonb

    tags: Optional[Dict]  # jsonb

    keywords: Optional[Dict]  # jsonb

    category_path: Optional[str]  # character varying

    view_count: Optional[int]  # integer

    trial_count: Optional[int]  # integer

    subscription_count: Optional[int]  # integer

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    published_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class EmployeesResponse(ORMBase):
    """Pydantic schema for platform_core.employees response"""

    id: UUID  # uuid
    employee_id: Optional[str]  # character varying
    email: str  # character varying
    username: Optional[str]  # character varying
    first_name: str  # character varying
    last_name: str  # character varying
    display_name: Optional[str]  # character varying
    avatar_url: Optional[str]  # text
    department: Optional[str]  # character varying
    job_title: Optional[str]  # character varying
    manager_id: Optional[UUID]  # uuid
    office_location: Optional[str]  # character varying
    access_level: str  # character varying
    password_hash: Optional[str]  # text
    must_change_password: Optional[bool]  # boolean
    password_changed_at: Optional[datetime]  # timestamp without time zone
    last_login_at: Optional[datetime]  # timestamp without time zone
    mfa_enabled: Optional[bool]  # boolean
    mfa_secret: Optional[str]  # text
    backup_codes: Optional[Dict]  # jsonb
    sso_provider: Optional[str]  # character varying
    sso_user_id: Optional[str]  # character varying
    status: str  # character varying
    employment_type: Optional[str]  # character varying
    start_date: Optional[date]  # date
    end_date: Optional[date]  # date
    tenant_access_scope: Optional[str]  # character varying
    accessible_tenants: Optional[Dict]  # jsonb
    feature_permissions: Optional[Dict]  # jsonb
    last_password_change: Optional[datetime]  # timestamp without time zone
    failed_login_attempts: Optional[int]  # integer
    locked_until: Optional[datetime]  # timestamp without time zone
    created_at: Optional[datetime]  # timestamp without time zone
    updated_at: Optional[datetime]  # timestamp without time zone
    created_by: Optional[UUID]  # uuid
    updated_by: Optional[UUID]  # uuid


class EmployeesCreate(ORMBase):
    """Pydantic schema for platform_core.employees create"""

    id: UUID  # uuid

    employee_id: str  # character varying

    first_name: str  # character varying

    last_name: str  # character varying

    email: str  # character varying

    department: Optional[str]  # character varying

    role: Optional[str]  # character varying

    status: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EmployeesUpdate(ORMBase):
    """Pydantic schema for platform_core.employees update"""

    id: UUID  # uuid

    employee_id: str  # character varying

    first_name: str  # character varying

    last_name: str  # character varying

    email: str  # character varying

    department: Optional[str]  # character varying

    role: Optional[str]  # character varying

    status: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TenantsResponse(ORMBase):
    """Pydantic schema for platform_core.tenants response"""

    id: UUID  # uuid
    slug: str  # character varying
    schema_name: str  # character varying
    name: str  # character varying
    display_name: Optional[str]  # character varying
    description: Optional[str]  # text
    tenant_type: str  # character varying
    industry: Optional[str]  # character varying
    industry_vertical: Optional[str]  # character varying
    company_size: Optional[str]  # character varying
    status: str  # character varying
    subscription_tier: str  # character varying
    country_code: Optional[str]  # character(2)
    data_residency: Optional[str]  # character varying
    compliance_level: Optional[str]  # character varying
    max_users: Optional[int]  # integer
    max_agents: Optional[int]  # integer
    max_storage_gb: Optional[int]  # integer
    schema_created_at: Optional[datetime]  # timestamp without time zone
    schema_version: Optional[str]  # character varying
    backup_enabled: Optional[bool]  # boolean
    created_at: Optional[datetime]  # timestamp without time zone
    updated_at: Optional[datetime]  # timestamp without time zone
    created_by: Optional[UUID]  # uuid
    updated_by: Optional[UUID]  # uuid


class TenantsCreate(ORMBase):
    """Pydantic schema for platform_core.tenants create"""

    id: UUID  # uuid

    tenant_name: str  # character varying

    tenant_slug: str  # character varying

    description: Optional[str]  # text

    industry: Optional[str]  # character varying

    region: Optional[str]  # character varying

    status: Optional[str]  # character varying

    subscription_tier: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TenantsUpdate(ORMBase):
    """Pydantic schema for platform_core.tenants update"""

    id: UUID  # uuid

    tenant_name: str  # character varying

    tenant_slug: str  # character varying

    description: Optional[str]  # text

    industry: Optional[str]  # character varying

    region: Optional[str]  # character varying

    status: Optional[str]  # character varying

    subscription_tier: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class RolesResponse(ORMBase):
    """Pydantic schema for platform_core.roles response"""

    id: UUID  # uuid
    role_name: str  # character varying
    description: Optional[str]  # text
    is_system_role: Optional[bool]  # boolean
    is_active: Optional[bool]  # boolean
    created_at: Optional[datetime]  # timestamp without time zone
    updated_at: Optional[datetime]  # timestamp without time zone
    created_by: Optional[UUID]  # uuid
    updated_by: Optional[UUID]  # uuid


class RolesCreate(ORMBase):
    """Pydantic schema for platform_core.roles create"""

    id: UUID  # uuid

    role_name: str  # character varying

    role_slug: str  # character varying

    description: Optional[str]  # text

    is_system_role: Optional[bool]  # boolean

    is_active: Optional[bool]  # boolean

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class RolesUpdate(ORMBase):
    """Pydantic schema for platform_core.roles update"""

    id: UUID  # uuid

    role_name: str  # character varying

    role_slug: str  # character varying

    description: Optional[str]  # text

    is_system_role: Optional[bool]  # boolean

    is_active: Optional[bool]  # boolean

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class PermissionsResponse(ORMBase):
    """Pydantic schema for platform_core.permissions response"""

    id: UUID  # uuid
    permission_name: str  # character varying
    permission_category: Optional[str]  # character varying
    description: Optional[str]  # text
    is_dangerous: Optional[bool]  # boolean
    created_at: Optional[datetime]  # timestamp without time zone


class PermissionsCreate(ORMBase):
    """Pydantic schema for platform_core.permissions create"""

    id: UUID  # uuid

    permission_name: str  # character varying

    permission_slug: str  # character varying

    description: Optional[str]  # text

    resource_type: Optional[str]  # character varying

    action: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class PermissionsUpdate(ORMBase):
    """Pydantic schema for platform_core.permissions update"""

    id: UUID  # uuid

    permission_name: str  # character varying

    permission_slug: str  # character varying

    description: Optional[str]  # text

    resource_type: Optional[str]  # character varying

    action: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class IntegrationTemplatesResponse(ORMBase):
    """Pydantic schema for platform_core.integration_templates response"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    integration_type_id: Optional[UUID]  # uuid

    category: Optional[str]  # character varying

    industry_vertical: Optional[str]  # character varying

    complexity_level: Optional[str]  # character varying

    business_processes: Optional[str]  # ARRAY

    data_transformation_included: Optional[bool]  # boolean

    workflow_orchestration_included: Optional[bool]  # boolean

    supported_operations: Optional[str]  # ARRAY

    api_coverage_level: Optional[str]  # character varying

    description: Optional[str]  # text

    use_cases: Optional[str]  # ARRAY

    prerequisites: Optional[str]  # ARRAY

    setup_complexity_hours: Optional[int]  # integer

    documentation_url: Optional[str]  # character varying

    setup_guide_url: Optional[str]  # character varying

    api_documentation_url: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    is_featured: Optional[bool]  # boolean

    is_public: Optional[bool]  # boolean

    total_deployments: Optional[int]  # integer

    success_rate: Optional[Decimal]  # numeric

    average_setup_time_hours: Optional[Decimal]  # numeric

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class IntegrationTemplatesCreate(ORMBase):
    """Pydantic schema for platform_core.integration_templates create"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    integration_type_id: Optional[UUID]  # uuid

    category: Optional[str]  # character varying

    industry_vertical: Optional[str]  # character varying

    complexity_level: Optional[str]  # character varying

    business_processes: Optional[str]  # ARRAY

    data_transformation_included: Optional[bool]  # boolean

    workflow_orchestration_included: Optional[bool]  # boolean

    supported_operations: Optional[str]  # ARRAY

    api_coverage_level: Optional[str]  # character varying

    description: Optional[str]  # text

    use_cases: Optional[str]  # ARRAY

    prerequisites: Optional[str]  # ARRAY

    setup_complexity_hours: Optional[int]  # integer

    documentation_url: Optional[str]  # character varying

    setup_guide_url: Optional[str]  # character varying

    api_documentation_url: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    is_featured: Optional[bool]  # boolean

    is_public: Optional[bool]  # boolean

    total_deployments: Optional[int]  # integer

    success_rate: Optional[Decimal]  # numeric

    average_setup_time_hours: Optional[Decimal]  # numeric

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class IntegrationTemplatesUpdate(ORMBase):
    """Pydantic schema for platform_core.integration_templates update"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    integration_type_id: Optional[UUID]  # uuid

    category: Optional[str]  # character varying

    industry_vertical: Optional[str]  # character varying

    complexity_level: Optional[str]  # character varying

    business_processes: Optional[str]  # ARRAY

    data_transformation_included: Optional[bool]  # boolean

    workflow_orchestration_included: Optional[bool]  # boolean

    supported_operations: Optional[str]  # ARRAY

    api_coverage_level: Optional[str]  # character varying

    description: Optional[str]  # text

    use_cases: Optional[str]  # ARRAY

    prerequisites: Optional[str]  # ARRAY

    setup_complexity_hours: Optional[int]  # integer

    documentation_url: Optional[str]  # character varying

    setup_guide_url: Optional[str]  # character varying

    api_documentation_url: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    is_featured: Optional[bool]  # boolean

    is_public: Optional[bool]  # boolean

    total_deployments: Optional[int]  # integer

    success_rate: Optional[Decimal]  # numeric

    average_setup_time_hours: Optional[Decimal]  # numeric

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EnvironmentsResponse(ORMBase):
    """Pydantic schema for platform_core.environments response"""

    environment_id: UUID  # uuid

    environment_name: str  # character varying

    environment_type: str  # character varying

    isolation_level: Optional[str]  # character varying

    cpu_cores: Optional[int]  # integer

    memory_gb: Optional[int]  # integer

    storage_gb: Optional[int]  # integer

    region: Optional[str]  # character varying

    status: Optional[str]  # character varying

    compliance_level: Optional[str]  # character varying

    audit_enabled: Optional[bool]  # boolean

    description: Optional[str]  # text

    approval_status: Optional[str]  # character varying

    compliance_requirements: Optional[Dict]  # jsonb

    security_classification: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    last_updated_at: Optional[datetime]  # timestamp with time zone


class EnvironmentsCreate(ORMBase):
    """Pydantic schema for platform_core.environments create"""

    environment_id: UUID  # uuid

    environment_name: str  # character varying

    environment_type: str  # character varying

    isolation_level: Optional[str]  # character varying

    cpu_cores: Optional[int]  # integer

    memory_gb: Optional[int]  # integer

    storage_gb: Optional[int]  # integer

    region: Optional[str]  # character varying

    status: Optional[str]  # character varying

    compliance_level: Optional[str]  # character varying

    audit_enabled: Optional[bool]  # boolean

    description: Optional[str]  # text

    approval_status: Optional[str]  # character varying

    compliance_requirements: Optional[Dict]  # jsonb

    security_classification: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    last_updated_at: Optional[datetime]  # timestamp with time zone


class EnvironmentsUpdate(ORMBase):
    """Pydantic schema for platform_core.environments update"""

    environment_id: UUID  # uuid

    environment_name: str  # character varying

    environment_type: str  # character varying

    isolation_level: Optional[str]  # character varying

    cpu_cores: Optional[int]  # integer

    memory_gb: Optional[int]  # integer

    storage_gb: Optional[int]  # integer

    region: Optional[str]  # character varying

    status: Optional[str]  # character varying

    compliance_level: Optional[str]  # character varying

    audit_enabled: Optional[bool]  # boolean

    description: Optional[str]  # text

    approval_status: Optional[str]  # character varying

    compliance_requirements: Optional[Dict]  # jsonb

    security_classification: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    last_updated_at: Optional[datetime]  # timestamp with time zone


class DeploymentPipelinesResponse(ORMBase):
    """Pydantic schema for platform_core.deployment_pipelines response"""

    pipeline_id: UUID  # uuid

    pipeline_name: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    source_environment_id: Optional[UUID]  # uuid

    target_environment_id: Optional[UUID]  # uuid

    approval_required: Optional[bool]  # boolean

    testing_required: Optional[bool]  # boolean

    minimum_test_coverage: Optional[Decimal]  # numeric

    performance_threshold: Optional[Dict]  # jsonb

    status: Optional[str]  # character varying

    is_default: Optional[bool]  # boolean

    description: Optional[str]  # text

    created_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    last_updated_at: Optional[datetime]  # timestamp with time zone


class DeploymentPipelinesCreate(ORMBase):
    """Pydantic schema for platform_core.deployment_pipelines create"""

    pipeline_id: UUID  # uuid

    pipeline_name: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    source_environment_id: Optional[UUID]  # uuid

    target_environment_id: Optional[UUID]  # uuid

    approval_required: Optional[bool]  # boolean

    testing_required: Optional[bool]  # boolean

    minimum_test_coverage: Optional[Decimal]  # numeric

    performance_threshold: Optional[Dict]  # jsonb

    status: Optional[str]  # character varying

    is_default: Optional[bool]  # boolean

    description: Optional[str]  # text

    created_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    last_updated_at: Optional[datetime]  # timestamp with time zone


class DeploymentPipelinesUpdate(ORMBase):
    """Pydantic schema for platform_core.deployment_pipelines update"""

    pipeline_id: UUID  # uuid

    pipeline_name: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    source_environment_id: Optional[UUID]  # uuid

    target_environment_id: Optional[UUID]  # uuid

    approval_required: Optional[bool]  # boolean

    testing_required: Optional[bool]  # boolean

    minimum_test_coverage: Optional[Decimal]  # numeric

    performance_threshold: Optional[Dict]  # jsonb

    status: Optional[str]  # character varying

    is_default: Optional[bool]  # boolean

    description: Optional[str]  # text

    created_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    last_updated_at: Optional[datetime]  # timestamp with time zone


class AgentConfigurationStrategyOverridesResponse(ORMBase):
    """Pydantic schema for platform_core.agent_configuration_strategy_overrides response"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    tenant_id: UUID  # uuid

    strategy_key: str  # character varying

    strategy_value: Dict  # jsonb

    override_reason: Optional[str]  # text

    approved_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class AgentConfigurationStrategyOverridesCreate(ORMBase):
    """Pydantic schema for platform_core.agent_configuration_strategy_overrides create"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    tenant_id: UUID  # uuid

    strategy_key: str  # character varying

    strategy_value: Dict  # jsonb

    override_reason: Optional[str]  # text

    approved_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class AgentConfigurationStrategyOverridesUpdate(ORMBase):
    """Pydantic schema for platform_core.agent_configuration_strategy_overrides update"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    tenant_id: UUID  # uuid

    strategy_key: str  # character varying

    strategy_value: Dict  # jsonb

    override_reason: Optional[str]  # text

    approved_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class AgentPricingResponse(ORMBase):
    """Pydantic schema for platform_core.agent_pricing response"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    pricing_model_name: str  # character varying

    pricing_type: str  # character varying

    base_price: Optional[Decimal]  # numeric

    currency: Optional[str]  # character

    billing_frequency: Optional[str]  # character varying

    usage_unit: Optional[str]  # character varying

    price_per_unit: Optional[Decimal]  # numeric

    included_units: Optional[int]  # integer

    overage_price: Optional[Decimal]  # numeric

    tier_name: Optional[str]  # character varying

    user_limit: Optional[int]  # integer

    deployment_limit: Optional[int]  # integer

    feature_limits: Optional[Dict]  # jsonb

    volume_discounts: Optional[Dict]  # jsonb

    promotional_price: Optional[Decimal]  # numeric

    promotion_end_date: Optional[datetime]  # timestamp with time zone

    trial_period_days: Optional[int]  # integer

    setup_fee: Optional[Decimal]  # numeric

    cancellation_fee: Optional[Decimal]  # numeric

    is_active: Optional[bool]  # boolean

    effective_date: Optional[datetime]  # timestamp with time zone

    end_date: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid


class AgentPricingCreate(ORMBase):
    """Pydantic schema for platform_core.agent_pricing create"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    pricing_model_name: str  # character varying

    pricing_type: str  # character varying

    base_price: Optional[Decimal]  # numeric

    currency: Optional[str]  # character

    billing_frequency: Optional[str]  # character varying

    usage_unit: Optional[str]  # character varying

    price_per_unit: Optional[Decimal]  # numeric

    included_units: Optional[int]  # integer

    overage_price: Optional[Decimal]  # numeric

    tier_name: Optional[str]  # character varying

    user_limit: Optional[int]  # integer

    deployment_limit: Optional[int]  # integer

    feature_limits: Optional[Dict]  # jsonb

    volume_discounts: Optional[Dict]  # jsonb

    promotional_price: Optional[Decimal]  # numeric

    promotion_end_date: Optional[datetime]  # timestamp with time zone

    trial_period_days: Optional[int]  # integer

    setup_fee: Optional[Decimal]  # numeric

    cancellation_fee: Optional[Decimal]  # numeric

    is_active: Optional[bool]  # boolean

    effective_date: Optional[datetime]  # timestamp with time zone

    end_date: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid


class AgentPricingUpdate(ORMBase):
    """Pydantic schema for platform_core.agent_pricing update"""

    id: UUID  # uuid

    agent_id: UUID  # uuid

    pricing_model_name: str  # character varying

    pricing_type: str  # character varying

    base_price: Optional[Decimal]  # numeric

    currency: Optional[str]  # character

    billing_frequency: Optional[str]  # character varying

    usage_unit: Optional[str]  # character varying

    price_per_unit: Optional[Decimal]  # numeric

    included_units: Optional[int]  # integer

    overage_price: Optional[Decimal]  # numeric

    tier_name: Optional[str]  # character varying

    user_limit: Optional[int]  # integer

    deployment_limit: Optional[int]  # integer

    feature_limits: Optional[Dict]  # jsonb

    volume_discounts: Optional[Dict]  # jsonb

    promotional_price: Optional[Decimal]  # numeric

    promotion_end_date: Optional[datetime]  # timestamp with time zone

    trial_period_days: Optional[int]  # integer

    setup_fee: Optional[Decimal]  # numeric

    cancellation_fee: Optional[Decimal]  # numeric

    is_active: Optional[bool]  # boolean

    effective_date: Optional[datetime]  # timestamp with time zone

    end_date: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid


class CustomerConfigurationOverridesResponse(ORMBase):
    """Pydantic schema for platform_core.customer_configuration_overrides response"""

    id: UUID  # uuid

    tenant_id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    override_reason: Optional[str]  # text

    approved_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class CustomerConfigurationOverridesCreate(ORMBase):
    """Pydantic schema for platform_core.customer_configuration_overrides create"""

    id: UUID  # uuid

    tenant_id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    override_reason: Optional[str]  # text

    approved_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class CustomerConfigurationOverridesUpdate(ORMBase):
    """Pydantic schema for platform_core.customer_configuration_overrides update"""

    id: UUID  # uuid

    tenant_id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    override_reason: Optional[str]  # text

    approved_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class DeploymentApprovalsResponse(ORMBase):
    """Pydantic schema for platform_core.deployment_approvals response"""

    approval_id: UUID  # uuid

    deployment_id: UUID  # uuid

    required_approver_role: Optional[str]  # character varying

    approver_id: Optional[UUID]  # uuid

    approval_status: Optional[str]  # character varying

    approval_notes: Optional[str]  # text

    approved_at: Optional[datetime]  # timestamp with time zone

    business_justification: Optional[str]  # text

    risk_level: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    expires_at: Optional[datetime]  # timestamp with time zone


class DeploymentApprovalsCreate(ORMBase):
    """Pydantic schema for platform_core.deployment_approvals create"""

    approval_id: UUID  # uuid

    deployment_id: UUID  # uuid

    required_approver_role: Optional[str]  # character varying

    approver_id: Optional[UUID]  # uuid

    approval_status: Optional[str]  # character varying

    approval_notes: Optional[str]  # text

    approved_at: Optional[datetime]  # timestamp with time zone

    business_justification: Optional[str]  # text

    risk_level: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    expires_at: Optional[datetime]  # timestamp with time zone


class DeploymentApprovalsUpdate(ORMBase):
    """Pydantic schema for platform_core.deployment_approvals update"""

    approval_id: UUID  # uuid

    deployment_id: UUID  # uuid

    required_approver_role: Optional[str]  # character varying

    approver_id: Optional[UUID]  # uuid

    approval_status: Optional[str]  # character varying

    approval_notes: Optional[str]  # text

    approved_at: Optional[datetime]  # timestamp with time zone

    business_justification: Optional[str]  # text

    risk_level: Optional[str]  # character varying

    created_at: Optional[datetime]  # timestamp with time zone

    expires_at: Optional[datetime]  # timestamp with time zone


class DeploymentHistoryResponse(ORMBase):
    """Pydantic schema for platform_core.deployment_history response"""

    deployment_id: UUID  # uuid

    pipeline_id: Optional[UUID]  # uuid

    target_type: str  # character varying

    target_id: UUID  # uuid

    target_version: Optional[str]  # character varying

    target_name: Optional[str]  # character varying

    environment_id: Optional[UUID]  # uuid

    tenant_id: Optional[UUID]  # uuid

    deployment_status: Optional[str]  # character varying

    started_at: Optional[datetime]  # timestamp with time zone

    completed_at: Optional[datetime]  # timestamp with time zone

    started_by: Optional[UUID]  # uuid

    deployment_config: Optional[Dict]  # jsonb

    deployment_logs: Optional[str]  # text

    error_details: Optional[str]  # text

    success_details: Optional[str]  # text

    is_rollback: Optional[bool]  # boolean

    rolled_back_from: Optional[UUID]  # uuid

    rollback_reason: Optional[str]  # text

    deployment_duration_ms: Optional[int]  # integer

    health_check_passed: Optional[bool]  # boolean

    approval_status: Optional[str]  # character varying

    security_scan_status: Optional[str]  # character varying


class DeploymentHistoryCreate(ORMBase):
    """Pydantic schema for platform_core.deployment_history create"""

    deployment_id: UUID  # uuid

    pipeline_id: Optional[UUID]  # uuid

    target_type: str  # character varying

    target_id: UUID  # uuid

    target_version: Optional[str]  # character varying

    target_name: Optional[str]  # character varying

    environment_id: Optional[UUID]  # uuid

    tenant_id: Optional[UUID]  # uuid

    deployment_status: Optional[str]  # character varying

    started_at: Optional[datetime]  # timestamp with time zone

    completed_at: Optional[datetime]  # timestamp with time zone

    started_by: Optional[UUID]  # uuid

    deployment_config: Optional[Dict]  # jsonb

    deployment_logs: Optional[str]  # text

    error_details: Optional[str]  # text

    success_details: Optional[str]  # text

    is_rollback: Optional[bool]  # boolean

    rolled_back_from: Optional[UUID]  # uuid

    rollback_reason: Optional[str]  # text

    deployment_duration_ms: Optional[int]  # integer

    health_check_passed: Optional[bool]  # boolean

    approval_status: Optional[str]  # character varying

    security_scan_status: Optional[str]  # character varying


class DeploymentHistoryUpdate(ORMBase):
    """Pydantic schema for platform_core.deployment_history update"""

    deployment_id: UUID  # uuid

    pipeline_id: Optional[UUID]  # uuid

    target_type: str  # character varying

    target_id: UUID  # uuid

    target_version: Optional[str]  # character varying

    target_name: Optional[str]  # character varying

    environment_id: Optional[UUID]  # uuid

    tenant_id: Optional[UUID]  # uuid

    deployment_status: Optional[str]  # character varying

    started_at: Optional[datetime]  # timestamp with time zone

    completed_at: Optional[datetime]  # timestamp with time zone

    started_by: Optional[UUID]  # uuid

    deployment_config: Optional[Dict]  # jsonb

    deployment_logs: Optional[str]  # text

    error_details: Optional[str]  # text

    success_details: Optional[str]  # text

    is_rollback: Optional[bool]  # boolean

    rolled_back_from: Optional[UUID]  # uuid

    rollback_reason: Optional[str]  # text

    deployment_duration_ms: Optional[int]  # integer

    health_check_passed: Optional[bool]  # boolean

    approval_status: Optional[str]  # character varying

    security_scan_status: Optional[str]  # character varying


class DynamicConfigurationValuesResponse(ORMBase):
    """Pydantic schema for platform_core.dynamic_configuration_values response"""

    id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    config_type: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    environment: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class DynamicConfigurationValuesCreate(ORMBase):
    """Pydantic schema for platform_core.dynamic_configuration_values create"""

    id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    config_type: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    environment: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class DynamicConfigurationValuesUpdate(ORMBase):
    """Pydantic schema for platform_core.dynamic_configuration_values update"""

    id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    config_type: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    environment: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EmployeePermissionOverridesResponse(ORMBase):
    """Pydantic schema for platform_core.employee_permission_overrides response"""

    id: UUID  # uuid

    employee_id: UUID  # uuid

    permission_id: UUID  # uuid

    override_type: str  # character varying

    reason: Optional[str]  # text

    created_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EmployeePermissionOverridesCreate(ORMBase):
    """Pydantic schema for platform_core.employee_permission_overrides create"""

    id: UUID  # uuid

    employee_id: UUID  # uuid

    permission_id: UUID  # uuid

    override_type: str  # character varying

    reason: Optional[str]  # text

    created_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EmployeePermissionOverridesUpdate(ORMBase):
    """Pydantic schema for platform_core.employee_permission_overrides update"""

    id: UUID  # uuid

    employee_id: UUID  # uuid

    permission_id: UUID  # uuid

    override_type: str  # character varying

    reason: Optional[str]  # text

    created_by: Optional[UUID]  # uuid

    expires_at: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EmployeeRoleResponse(ORMBase):
    """Pydantic schema for platform_core.employee_roles response"""

    id: UUID  # uuid
    employee_id: UUID  # uuid
    role_id: UUID  # uuid
    assigned_at: Optional[datetime]  # timestamp without time zone
    assigned_by: Optional[UUID]  # uuid
    expires_at: Optional[datetime]  # timestamp without time zone


class EmployeeRoleCreate(ORMBase):
    """Pydantic schema for platform_core.employee_roles create"""

    id: UUID  # uuid
    employee_id: UUID  # uuid
    role_id: UUID  # uuid
    assigned_at: Optional[datetime]  # timestamp without time zone
    assigned_by: Optional[UUID]  # uuid
    expires_at: Optional[datetime]  # timestamp without time zone


class EmployeeRoleUpdate(ORMBase):
    """Pydantic schema for platform_core.employee_roles update"""

    id: UUID  # uuid
    employee_id: UUID  # uuid
    role_id: UUID  # uuid
    assigned_at: Optional[datetime]  # timestamp without time zone
    assigned_by: Optional[UUID]  # uuid
    expires_at: Optional[datetime]  # timestamp without time zone


class EnvironmentConfigurationValuesResponse(ORMBase):
    """Pydantic schema for platform_core.environment_configuration_values response"""

    id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    environment: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EnvironmentConfigurationValuesCreate(ORMBase):
    """Pydantic schema for platform_core.environment_configuration_values create"""

    id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    environment: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EnvironmentConfigurationValuesUpdate(ORMBase):
    """Pydantic schema for platform_core.environment_configuration_values update"""

    id: UUID  # uuid

    config_key: str  # character varying

    config_value: Dict  # jsonb

    environment: str  # character varying

    tenant_id: Optional[UUID]  # uuid

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EnvironmentResourcesResponse(ORMBase):
    """Pydantic schema for platform_core.environment_resources response"""

    resource_id: UUID  # uuid

    environment_id: UUID  # uuid

    tenant_id: Optional[UUID]  # uuid

    allocated_cpu_cores: Optional[Decimal]  # numeric

    allocated_memory_gb: Optional[Decimal]  # numeric

    allocated_storage_gb: Optional[int]  # integer

    current_cpu_usage: Optional[Decimal]  # numeric

    current_memory_usage: Optional[Decimal]  # numeric

    current_storage_usage: Optional[int]  # integer

    estimated_monthly_cost: Optional[Decimal]  # numeric

    last_monitored_at: Optional[datetime]  # timestamp with time zone

    resource_status: Optional[str]  # character varying

    resource_quota_config: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EnvironmentResourcesCreate(ORMBase):
    """Pydantic schema for platform_core.environment_resources create"""

    resource_id: UUID  # uuid

    environment_id: UUID  # uuid

    tenant_id: Optional[UUID]  # uuid

    allocated_cpu_cores: Optional[Decimal]  # numeric

    allocated_memory_gb: Optional[Decimal]  # numeric

    allocated_storage_gb: Optional[int]  # integer

    current_cpu_usage: Optional[Decimal]  # numeric

    current_memory_usage: Optional[Decimal]  # numeric

    current_storage_usage: Optional[int]  # integer

    estimated_monthly_cost: Optional[Decimal]  # numeric

    last_monitored_at: Optional[datetime]  # timestamp with time zone

    resource_status: Optional[str]  # character varying

    resource_quota_config: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class EnvironmentResourcesUpdate(ORMBase):
    """Pydantic schema for platform_core.environment_resources update"""

    resource_id: UUID  # uuid

    environment_id: UUID  # uuid

    tenant_id: Optional[UUID]  # uuid

    allocated_cpu_cores: Optional[Decimal]  # numeric

    allocated_memory_gb: Optional[Decimal]  # numeric

    allocated_storage_gb: Optional[int]  # integer

    current_cpu_usage: Optional[Decimal]  # numeric

    current_memory_usage: Optional[Decimal]  # numeric

    current_storage_usage: Optional[int]  # integer

    estimated_monthly_cost: Optional[Decimal]  # numeric

    last_monitored_at: Optional[datetime]  # timestamp with time zone

    resource_status: Optional[str]  # character varying

    resource_quota_config: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class IntegrationTemplateVersionsResponse(ORMBase):
    """Pydantic schema for platform_core.integration_template_versions response"""

    id: UUID  # uuid

    template_id: UUID  # uuid

    version_number: str  # character varying

    version_tag: Optional[str]  # character varying

    is_current_version: Optional[bool]  # boolean

    git_repository_url: Optional[str]  # character varying

    git_commit_hash: Optional[str]  # character varying

    git_branch: Optional[str]  # character varying

    git_tag: Optional[str]  # character varying

    integration_code_package: Optional[Dict]  # jsonb

    data_transformation_rules: Optional[Dict]  # jsonb

    business_process_workflows: Optional[Dict]  # jsonb

    configuration_strategy: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    customizable_settings: Optional[str]  # ARRAY

    protected_settings: Optional[str]  # ARRAY

    retry_policy_config: Optional[Dict]  # jsonb

    circuit_breaker_config: Optional[Dict]  # jsonb

    fallback_behavior_config: Optional[Dict]  # jsonb

    mcp_protocol_version: Optional[str]  # character varying

    mcp_required_capabilities: Optional[str]  # ARRAY

    mcp_tool_configurations: Optional[Dict]  # jsonb

    mcp_connection_settings: Optional[Dict]  # jsonb

    changes_from_previous: Optional[str]  # text

    breaking_changes: Optional[bool]  # boolean

    migration_guide: Optional[str]  # text

    compatibility_notes: Optional[str]  # text

    test_results: Optional[Dict]  # jsonb

    security_scan_results: Optional[Dict]  # jsonb

    performance_benchmarks: Optional[Dict]  # jsonb

    release_date: Optional[datetime]  # timestamp with time zone

    deprecation_date: Optional[datetime]  # timestamp with time zone

    end_of_life_date: Optional[datetime]  # timestamp with time zone

    released_by: Optional[UUID]  # uuid


class IntegrationTemplateVersionsCreate(ORMBase):
    """Pydantic schema for platform_core.integration_template_versions create"""

    id: UUID  # uuid

    template_id: UUID  # uuid

    version_number: str  # character varying

    version_tag: Optional[str]  # character varying

    is_current_version: Optional[bool]  # boolean

    git_repository_url: Optional[str]  # character varying

    git_commit_hash: Optional[str]  # character varying

    git_branch: Optional[str]  # character varying

    git_tag: Optional[str]  # character varying

    integration_code_package: Optional[Dict]  # jsonb

    data_transformation_rules: Optional[Dict]  # jsonb

    business_process_workflows: Optional[Dict]  # jsonb

    configuration_strategy: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    customizable_settings: Optional[str]  # ARRAY

    protected_settings: Optional[str]  # ARRAY

    retry_policy_config: Optional[Dict]  # jsonb

    circuit_breaker_config: Optional[Dict]  # jsonb

    fallback_behavior_config: Optional[Dict]  # jsonb

    mcp_protocol_version: Optional[str]  # character varying

    mcp_required_capabilities: Optional[str]  # ARRAY

    mcp_tool_configurations: Optional[Dict]  # jsonb

    mcp_connection_settings: Optional[Dict]  # jsonb

    changes_from_previous: Optional[str]  # text

    breaking_changes: Optional[bool]  # boolean

    migration_guide: Optional[str]  # text

    compatibility_notes: Optional[str]  # text

    test_results: Optional[Dict]  # jsonb

    security_scan_results: Optional[Dict]  # jsonb

    performance_benchmarks: Optional[Dict]  # jsonb

    release_date: Optional[datetime]  # timestamp with time zone

    deprecation_date: Optional[datetime]  # timestamp with time zone

    end_of_life_date: Optional[datetime]  # timestamp with time zone

    released_by: Optional[UUID]  # uuid


class IntegrationTemplateVersionsUpdate(ORMBase):
    """Pydantic schema for platform_core.integration_template_versions update"""

    id: UUID  # uuid

    template_id: UUID  # uuid

    version_number: str  # character varying

    version_tag: Optional[str]  # character varying

    is_current_version: Optional[bool]  # boolean

    git_repository_url: Optional[str]  # character varying

    git_commit_hash: Optional[str]  # character varying

    git_branch: Optional[str]  # character varying

    git_tag: Optional[str]  # character varying

    integration_code_package: Optional[Dict]  # jsonb

    data_transformation_rules: Optional[Dict]  # jsonb

    business_process_workflows: Optional[Dict]  # jsonb

    configuration_strategy: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    customizable_settings: Optional[str]  # ARRAY

    protected_settings: Optional[str]  # ARRAY

    retry_policy_config: Optional[Dict]  # jsonb

    circuit_breaker_config: Optional[Dict]  # jsonb

    fallback_behavior_config: Optional[Dict]  # jsonb

    mcp_protocol_version: Optional[str]  # character varying

    mcp_required_capabilities: Optional[str]  # ARRAY

    mcp_tool_configurations: Optional[Dict]  # jsonb

    mcp_connection_settings: Optional[Dict]  # jsonb

    changes_from_previous: Optional[str]  # text

    breaking_changes: Optional[bool]  # boolean

    migration_guide: Optional[str]  # text

    compatibility_notes: Optional[str]  # text

    test_results: Optional[Dict]  # jsonb

    security_scan_results: Optional[Dict]  # jsonb

    performance_benchmarks: Optional[Dict]  # jsonb

    release_date: Optional[datetime]  # timestamp with time zone

    deprecation_date: Optional[datetime]  # timestamp with time zone

    end_of_life_date: Optional[datetime]  # timestamp with time zone

    released_by: Optional[UUID]  # uuid


class IntegrationTypesResponse(ORMBase):
    """Pydantic schema for platform_core.integration_types response"""

    id: UUID  # uuid

    type_name: str  # character varying

    type_slug: str  # character varying

    category: Optional[str]  # character varying

    communication_pattern: Optional[str]  # character varying

    supported_protocols: Optional[str]  # ARRAY

    default_port: Optional[int]  # integer

    requires_persistent_connection: Optional[bool]  # boolean

    supports_bidirectional: Optional[bool]  # boolean

    supported_auth_methods: Optional[str]  # ARRAY

    requires_credentials: Optional[bool]  # boolean

    supports_credential_rotation: Optional[bool]  # boolean

    configuration_schema: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    supports_batch_operations: Optional[bool]  # boolean

    supports_real_time: Optional[bool]  # boolean

    supports_data_transformation: Optional[bool]  # boolean

    max_concurrent_connections: Optional[int]  # integer

    default_retry_policy: Optional[Dict]  # jsonb

    default_circuit_breaker_config: Optional[Dict]  # jsonb

    default_timeout_seconds: Optional[int]  # integer

    is_active: Optional[bool]  # boolean

    is_mcp_based: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class IntegrationTypesCreate(ORMBase):
    """Pydantic schema for platform_core.integration_types create"""

    id: UUID  # uuid

    type_name: str  # character varying

    type_slug: str  # character varying

    category: Optional[str]  # character varying

    communication_pattern: Optional[str]  # character varying

    supported_protocols: Optional[str]  # ARRAY

    default_port: Optional[int]  # integer

    requires_persistent_connection: Optional[bool]  # boolean

    supports_bidirectional: Optional[bool]  # boolean

    supported_auth_methods: Optional[str]  # ARRAY

    requires_credentials: Optional[bool]  # boolean

    supports_credential_rotation: Optional[bool]  # boolean

    configuration_schema: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    supports_batch_operations: Optional[bool]  # boolean

    supports_real_time: Optional[bool]  # boolean

    supports_data_transformation: Optional[bool]  # boolean

    max_concurrent_connections: Optional[int]  # integer

    default_retry_policy: Optional[Dict]  # jsonb

    default_circuit_breaker_config: Optional[Dict]  # jsonb

    default_timeout_seconds: Optional[int]  # integer

    is_active: Optional[bool]  # boolean

    is_mcp_based: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class IntegrationTypesUpdate(ORMBase):
    """Pydantic schema for platform_core.integration_types update"""

    id: UUID  # uuid

    type_name: str  # character varying

    type_slug: str  # character varying

    category: Optional[str]  # character varying

    communication_pattern: Optional[str]  # character varying

    supported_protocols: Optional[str]  # ARRAY

    default_port: Optional[int]  # integer

    requires_persistent_connection: Optional[bool]  # boolean

    supports_bidirectional: Optional[bool]  # boolean

    supported_auth_methods: Optional[str]  # ARRAY

    requires_credentials: Optional[bool]  # boolean

    supports_credential_rotation: Optional[bool]  # boolean

    configuration_schema: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    supports_batch_operations: Optional[bool]  # boolean

    supports_real_time: Optional[bool]  # boolean

    supports_data_transformation: Optional[bool]  # boolean

    max_concurrent_connections: Optional[int]  # integer

    default_retry_policy: Optional[Dict]  # jsonb

    default_circuit_breaker_config: Optional[Dict]  # jsonb

    default_timeout_seconds: Optional[int]  # integer

    is_active: Optional[bool]  # boolean

    is_mcp_based: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class RolePermissionResponse(ORMBase):
    """Pydantic schema for platform_core.role_permissions response"""

    id: UUID  # uuid
    role_id: UUID  # uuid
    permission_id: UUID  # uuid
    assigned_at: Optional[datetime]  # timestamp without time zone
    assigned_by: Optional[UUID]  # uuid


class RolePermissionCreate(ORMBase):
    """Pydantic schema for platform_core.role_permissions create"""

    id: UUID  # uuid

    role_id: UUID  # uuid

    permission_id: UUID  # uuid

    created_at: Optional[datetime]  # timestamp with time zone


class RolePermissionUpdate(ORMBase):
    """Pydantic schema for platform_core.role_permissions update"""

    id: UUID  # uuid

    role_id: UUID  # uuid

    permission_id: UUID  # uuid

    created_at: Optional[datetime]  # timestamp with time zone


class SchemaMetadataResponse(ORMBase):
    """Pydantic schema for platform_core.schema_metadata response"""

    id: UUID  # uuid

    file_name: str  # text

    schema_name: str  # text

    processed_at: Optional[datetime]  # timestamp with time zone

    status: Optional[str]  # text

    table_count: Optional[int]  # integer


class SchemaMetadataCreate(ORMBase):
    """Pydantic schema for platform_core.schema_metadata create"""

    id: UUID  # uuid

    file_name: str  # text

    schema_name: str  # text

    processed_at: Optional[datetime]  # timestamp with time zone

    status: Optional[str]  # text

    table_count: Optional[int]  # integer


class SchemaMetadataUpdate(ORMBase):
    """Pydantic schema for platform_core.schema_metadata update"""

    id: UUID  # uuid

    file_name: str  # text

    schema_name: str  # text

    processed_at: Optional[datetime]  # timestamp with time zone

    status: Optional[str]  # text

    table_count: Optional[int]  # integer


class TenantAgentSubscriptionResponse(ORMBase):
    """Pydantic schema for platform_core.tenant_agent_subscriptions response"""

    id: UUID  # uuid

    tenant_id: UUID  # uuid

    agent_id: UUID  # uuid

    subscription_type: Optional[str]  # character varying

    subscription_status: Optional[str]  # character varying

    agent_version: Optional[str]  # character varying

    start_date: Optional[datetime]  # timestamp with time zone

    end_date: Optional[datetime]  # timestamp with time zone

    trial_end_date: Optional[datetime]  # timestamp with time zone

    auto_renew: Optional[bool]  # boolean

    monthly_price: Optional[Decimal]  # numeric

    usage_limits: Optional[Dict]  # jsonb

    billing_cycle: Optional[str]  # character varying

    deployment_approved: Optional[bool]  # boolean

    max_deployments: Optional[int]  # integer

    current_deployments: Optional[int]  # integer

    customization_level: Optional[str]  # character varying

    custom_traits_allowed: Optional[bool]  # boolean

    config_override_allowed: Optional[bool]  # boolean

    support_level: Optional[str]  # character varying

    sla_response_hours: Optional[int]  # integer

    dedicated_support: Optional[bool]  # boolean

    total_usage_hours: Optional[Decimal]  # numeric

    last_deployment: Optional[datetime]  # timestamp with time zone

    usage_statistics: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class TenantAgentSubscriptionCreate(ORMBase):
    """Pydantic schema for platform_core.tenant_agent_subscriptions create"""

    id: UUID  # uuid

    tenant_id: UUID  # uuid

    agent_id: UUID  # uuid

    subscription_type: Optional[str]  # character varying

    subscription_status: Optional[str]  # character varying

    agent_version: Optional[str]  # character varying

    start_date: Optional[datetime]  # timestamp with time zone

    end_date: Optional[datetime]  # timestamp with time zone

    trial_end_date: Optional[datetime]  # timestamp with time zone

    auto_renew: Optional[bool]  # boolean

    monthly_price: Optional[Decimal]  # numeric

    usage_limits: Optional[Dict]  # jsonb

    billing_cycle: Optional[str]  # character varying

    deployment_approved: Optional[bool]  # boolean

    max_deployments: Optional[int]  # integer

    current_deployments: Optional[int]  # integer

    customization_level: Optional[str]  # character varying

    custom_traits_allowed: Optional[bool]  # boolean

    config_override_allowed: Optional[bool]  # boolean

    support_level: Optional[str]  # character varying

    sla_response_hours: Optional[int]  # integer

    dedicated_support: Optional[bool]  # boolean

    total_usage_hours: Optional[Decimal]  # numeric

    last_deployment: Optional[datetime]  # timestamp with time zone

    usage_statistics: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class TenantAgentSubscriptionUpdate(ORMBase):
    """Pydantic schema for platform_core.tenant_agent_subscriptions update"""

    id: UUID  # uuid

    tenant_id: UUID  # uuid

    agent_id: UUID  # uuid

    subscription_type: Optional[str]  # character varying

    subscription_status: Optional[str]  # character varying

    agent_version: Optional[str]  # character varying

    start_date: Optional[datetime]  # timestamp with time zone

    end_date: Optional[datetime]  # timestamp with time zone

    trial_end_date: Optional[datetime]  # timestamp with time zone

    auto_renew: Optional[bool]  # boolean

    monthly_price: Optional[Decimal]  # numeric

    usage_limits: Optional[Dict]  # jsonb

    billing_cycle: Optional[str]  # character varying

    deployment_approved: Optional[bool]  # boolean

    max_deployments: Optional[int]  # integer

    current_deployments: Optional[int]  # integer

    customization_level: Optional[str]  # character varying

    custom_traits_allowed: Optional[bool]  # boolean

    config_override_allowed: Optional[bool]  # boolean

    support_level: Optional[str]  # character varying

    sla_response_hours: Optional[int]  # integer

    dedicated_support: Optional[bool]  # boolean

    total_usage_hours: Optional[Decimal]  # numeric

    last_deployment: Optional[datetime]  # timestamp with time zone

    usage_statistics: Optional[Dict]  # jsonb

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone

    created_by: Optional[UUID]  # uuid

    updated_by: Optional[UUID]  # uuid


class TraitConfigurationTemplatesResponse(ORMBase):
    """Pydantic schema for platform_core.trait_configuration_templates response"""

    id: UUID  # uuid

    trait_id: UUID  # uuid

    template_name: str  # character varying

    configuration_data: Dict  # jsonb

    description: Optional[str]  # text

    usage_instructions: Optional[str]  # text

    is_default: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TraitConfigurationTemplatesCreate(ORMBase):
    """Pydantic schema for platform_core.trait_configuration_templates create"""

    id: UUID  # uuid

    trait_id: UUID  # uuid

    template_name: str  # character varying

    configuration_data: Dict  # jsonb

    description: Optional[str]  # text

    usage_instructions: Optional[str]  # text

    is_default: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TraitConfigurationTemplatesUpdate(ORMBase):
    """Pydantic schema for platform_core.trait_configuration_templates update"""

    id: UUID  # uuid

    trait_id: UUID  # uuid

    template_name: str  # character varying

    configuration_data: Dict  # jsonb

    description: Optional[str]  # text

    usage_instructions: Optional[str]  # text

    is_default: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TraitDependenciesResponse(ORMBase):
    """Pydantic schema for platform_core.trait_dependencies response"""

    id: UUID  # uuid

    source_trait_id: UUID  # uuid

    target_trait_id: UUID  # uuid

    dependency_type: str  # character varying

    relationship_strength: Optional[str]  # character varying

    source_min_version: Optional[str]  # character varying

    source_max_version: Optional[str]  # character varying

    target_min_version: Optional[str]  # character varying

    target_max_version: Optional[str]  # character varying

    validation_error_message: Optional[str]  # text

    description: Optional[str]  # text

    rationale: Optional[str]  # text

    is_active: Optional[bool]  # boolean

    is_enforced: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TraitDependenciesCreate(ORMBase):
    """Pydantic schema for platform_core.trait_dependencies create"""

    id: UUID  # uuid

    source_trait_id: UUID  # uuid

    target_trait_id: UUID  # uuid

    dependency_type: str  # character varying

    relationship_strength: Optional[str]  # character varying

    source_min_version: Optional[str]  # character varying

    source_max_version: Optional[str]  # character varying

    target_min_version: Optional[str]  # character varying

    target_max_version: Optional[str]  # character varying

    validation_error_message: Optional[str]  # text

    description: Optional[str]  # text

    rationale: Optional[str]  # text

    is_active: Optional[bool]  # boolean

    is_enforced: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TraitDependenciesUpdate(ORMBase):
    """Pydantic schema for platform_core.trait_dependencies update"""

    id: UUID  # uuid

    source_trait_id: UUID  # uuid

    target_trait_id: UUID  # uuid

    dependency_type: str  # character varying

    relationship_strength: Optional[str]  # character varying

    source_min_version: Optional[str]  # character varying

    source_max_version: Optional[str]  # character varying

    target_min_version: Optional[str]  # character varying

    target_max_version: Optional[str]  # character varying

    validation_error_message: Optional[str]  # text

    description: Optional[str]  # text

    rationale: Optional[str]  # text

    is_active: Optional[bool]  # boolean

    is_enforced: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TraitVersionsResponse(ORMBase):
    """Pydantic schema for platform_core.trait_versions response"""

    id: UUID  # uuid

    trait_id: UUID  # uuid

    version_number: str  # character varying

    version_tag: Optional[str]  # character varying

    is_current_version: Optional[bool]  # boolean

    implementation_package_url: Optional[str]  # character varying

    implementation_checksum: Optional[str]  # character varying

    configuration_schema: Optional[Dict]  # jsonb

    breaking_changes_from_previous: Optional[bool]  # boolean

    release_date: Optional[datetime]  # timestamp with time zone

    deprecation_date: Optional[datetime]  # timestamp with time zone

    released_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone


class TraitVersionsCreate(ORMBase):
    """Pydantic schema for platform_core.trait_versions create"""

    id: UUID  # uuid

    trait_id: UUID  # uuid

    version_number: str  # character varying

    version_tag: Optional[str]  # character varying

    is_current_version: Optional[bool]  # boolean

    implementation_package_url: Optional[str]  # character varying

    implementation_checksum: Optional[str]  # character varying

    configuration_schema: Optional[Dict]  # jsonb

    breaking_changes_from_previous: Optional[bool]  # boolean

    release_date: Optional[datetime]  # timestamp with time zone

    deprecation_date: Optional[datetime]  # timestamp with time zone

    released_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone


class TraitVersionsUpdate(ORMBase):
    """Pydantic schema for platform_core.trait_versions update"""

    id: UUID  # uuid

    trait_id: UUID  # uuid

    version_number: str  # character varying

    version_tag: Optional[str]  # character varying

    is_current_version: Optional[bool]  # boolean

    implementation_package_url: Optional[str]  # character varying

    implementation_checksum: Optional[str]  # character varying

    configuration_schema: Optional[Dict]  # jsonb

    breaking_changes_from_previous: Optional[bool]  # boolean

    release_date: Optional[datetime]  # timestamp with time zone

    deprecation_date: Optional[datetime]  # timestamp with time zone

    released_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone


class TraitsResponse(ORMBase):
    """Pydantic schema for platform_core.traits response"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    category: Optional[str]  # character varying

    trait_type: Optional[str]  # character varying

    implementation_methods: Optional[str]  # ARRAY

    target_layer: Optional[str]  # character varying

    has_configuration: Optional[bool]  # boolean

    configuration_schema: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    description: Optional[str]  # text

    documentation_url: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TraitsCreate(ORMBase):
    """Pydantic schema for platform_core.traits create"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    category: Optional[str]  # character varying

    trait_type: Optional[str]  # character varying

    implementation_methods: Optional[str]  # ARRAY

    target_layer: Optional[str]  # character varying

    has_configuration: Optional[bool]  # boolean

    configuration_schema: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    description: Optional[str]  # text

    documentation_url: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class TraitsUpdate(ORMBase):
    """Pydantic schema for platform_core.traits update"""

    id: UUID  # uuid

    name: str  # character varying

    slug: str  # character varying

    category: Optional[str]  # character varying

    trait_type: Optional[str]  # character varying

    implementation_methods: Optional[str]  # ARRAY

    target_layer: Optional[str]  # character varying

    has_configuration: Optional[bool]  # boolean

    configuration_schema: Optional[Dict]  # jsonb

    default_configuration: Optional[Dict]  # jsonb

    description: Optional[str]  # text

    documentation_url: Optional[str]  # character varying

    is_active: Optional[bool]  # boolean

    created_by: Optional[UUID]  # uuid

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class UserRegistryResponse(ORMBase):
    """Pydantic schema for platform_core.user_registry response"""

    id: UUID  # uuid

    email: str  # character varying

    first_name: Optional[str]  # character varying

    last_name: Optional[str]  # character varying

    status: Optional[str]  # character varying

    last_login: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class UserRegistryCreate(ORMBase):
    """Pydantic schema for platform_core.user_registry create"""

    id: UUID  # uuid

    email: str  # character varying

    first_name: Optional[str]  # character varying

    last_name: Optional[str]  # character varying

    status: Optional[str]  # character varying

    last_login: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


class UserRegistryUpdate(ORMBase):
    """Pydantic schema for platform_core.user_registry update"""

    id: UUID  # uuid

    email: str  # character varying

    first_name: Optional[str]  # character varying

    last_name: Optional[str]  # character varying

    status: Optional[str]  # character varying

    last_login: Optional[datetime]  # timestamp with time zone

    created_at: Optional[datetime]  # timestamp with time zone

    updated_at: Optional[datetime]  # timestamp with time zone


# ============================================================================
# API ENDPOINTS
# ============================================================================

# ============================================================================
# AGENTS ENDPOINTS
# ============================================================================

# Agents endpoints moved to platform routers

# ============================================================================
# AGENTVERSIONS ENDPOINTS
# ============================================================================

@router.get('/agent_versions/', response_model=List[AgentVersionsResponse])
def get_agent_versions(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all agent_versions records"""
    agent_versions = db.query(AgentVersions).offset(skip).limit(limit).all()
    return agent_versions

@router.get('/agent_versions/{item_id}', response_model=AgentVersionsResponse)
def get_agent_versions_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get agent_versions by ID"""
    agent_versions = db.query(AgentVersions).filter(AgentVersions.id == item_id).first()
    if not agent_versions:
        raise HTTPException(status_code=404, detail='AgentVersions not found')
    return agent_versions

@router.post('/agent_versions/', response_model=AgentVersionsResponse)
def create_agent_versions(item: AgentVersionsCreate, db: Session = Depends(get_db)):
    """Create new agent_versions"""
    db_agent_versions = AgentVersions(**item.dict())
    db.add(db_agent_versions)
    db.commit()
    db.refresh(db_agent_versions)
    return db_agent_versions

@router.put('/agent_versions/{item_id}', response_model=AgentVersionsResponse)
def update_agent_versions(item_id: UUID, item: AgentVersionsUpdate, db: Session = Depends(get_db)):
    """Update agent_versions"""
    db_agent_versions = db.query(AgentVersions).filter(AgentVersions.id == item_id).first()
    if not db_agent_versions:
        raise HTTPException(status_code=404, detail='AgentVersions not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_versions, key, value)
    
    db.commit()
    db.refresh(db_agent_versions)
    return db_agent_versions

@router.delete('/agent_versions/{item_id}')
def delete_agent_versions(item_id: UUID, db: Session = Depends(get_db)):
    """Delete agent_versions"""
    db_agent_versions = db.query(AgentVersions).filter(AgentVersions.id == item_id).first()
    if not db_agent_versions:
        raise HTTPException(status_code=404, detail='AgentVersions not found')
    
    db.delete(db_agent_versions)
    db.commit()
    return {'message': 'AgentVersions deleted successfully'}

# ============================================================================
# AGENTTEMPLATES ENDPOINTS
# ============================================================================

@router.get('/agent_templates/', response_model=List[AgentTemplatesResponse])
def get_agent_templates(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all agent_templates records"""
    agent_templates = db.query(AgentTemplates).offset(skip).limit(limit).all()
    return agent_templates

@router.get('/agent_templates/{item_id}', response_model=AgentTemplatesResponse)
def get_agent_templates_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get agent_templates by ID"""
    agent_templates = db.query(AgentTemplates).filter(AgentTemplates.id == item_id).first()
    if not agent_templates:
        raise HTTPException(status_code=404, detail='AgentTemplates not found')
    return agent_templates

@router.post('/agent_templates/', response_model=AgentTemplatesResponse)
def create_agent_templates(item: AgentTemplatesCreate, db: Session = Depends(get_db)):
    """Create new agent_templates"""
    db_agent_templates = AgentTemplates(**item.dict())
    db.add(db_agent_templates)
    db.commit()
    db.refresh(db_agent_templates)
    return db_agent_templates

@router.put('/agent_templates/{item_id}', response_model=AgentTemplatesResponse)
def update_agent_templates(item_id: UUID, item: AgentTemplatesUpdate, db: Session = Depends(get_db)):
    """Update agent_templates"""
    db_agent_templates = db.query(AgentTemplates).filter(AgentTemplates.id == item_id).first()
    if not db_agent_templates:
        raise HTTPException(status_code=404, detail='AgentTemplates not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_templates, key, value)
    
    db.commit()
    db.refresh(db_agent_templates)
    return db_agent_templates

@router.delete('/agent_templates/{item_id}')
def delete_agent_templates(item_id: UUID, db: Session = Depends(get_db)):
    """Delete agent_templates"""
    db_agent_templates = db.query(AgentTemplates).filter(AgentTemplates.id == item_id).first()
    if not db_agent_templates:
        raise HTTPException(status_code=404, detail='AgentTemplates not found')
    
    db.delete(db_agent_templates)
    db.commit()
    return {'message': 'AgentTemplates deleted successfully'}

# ============================================================================
# AGENTTRAITS ENDPOINTS
# ============================================================================

@router.get('/agent_traits/', response_model=List[AgentTraitsResponse])
def get_agent_traits(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all agent_traits records"""
    agent_traits = db.query(AgentTraits).offset(skip).limit(limit).all()
    return agent_traits

@router.get('/agent_traits/{item_id}', response_model=AgentTraitsResponse)
def get_agent_traits_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get agent_traits by ID"""
    agent_traits = db.query(AgentTraits).filter(AgentTraits.id == item_id).first()
    if not agent_traits:
        raise HTTPException(status_code=404, detail='AgentTraits not found')
    return agent_traits

@router.post('/agent_traits/', response_model=AgentTraitsResponse)
def create_agent_traits(item: AgentTraitsCreate, db: Session = Depends(get_db)):
    """Create new agent_traits"""
    db_agent_traits = AgentTraits(**item.dict())
    db.add(db_agent_traits)
    db.commit()
    db.refresh(db_agent_traits)
    return db_agent_traits

@router.put('/agent_traits/{item_id}', response_model=AgentTraitsResponse)
def update_agent_traits(item_id: UUID, item: AgentTraitsUpdate, db: Session = Depends(get_db)):
    """Update agent_traits"""
    db_agent_traits = db.query(AgentTraits).filter(AgentTraits.id == item_id).first()
    if not db_agent_traits:
        raise HTTPException(status_code=404, detail='AgentTraits not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_traits, key, value)
    
    db.commit()
    db.refresh(db_agent_traits)
    return db_agent_traits

@router.delete('/agent_traits/{item_id}')
def delete_agent_traits(item_id: UUID, db: Session = Depends(get_db)):
    """Delete agent_traits"""
    db_agent_traits = db.query(AgentTraits).filter(AgentTraits.id == item_id).first()
    if not db_agent_traits:
        raise HTTPException(status_code=404, detail='AgentTraits not found')
    
    db.delete(db_agent_traits)
    db.commit()
    return {'message': 'AgentTraits deleted successfully'}

# ============================================================================
# AGENTMARKETPLACE ENDPOINTS
# ============================================================================

@router.get('/agent_marketplace/', response_model=List[AgentMarketplaceResponse])
def get_agent_marketplace(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all agent_marketplace records"""
    agent_marketplace = db.query(AgentMarketplace).offset(skip).limit(limit).all()
    return agent_marketplace

@router.get('/agent_marketplace/{item_id}', response_model=AgentMarketplaceResponse)
def get_agent_marketplace_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get agent_marketplace by ID"""
    agent_marketplace = db.query(AgentMarketplace).filter(AgentMarketplace.id == item_id).first()
    if not agent_marketplace:
        raise HTTPException(status_code=404, detail='AgentMarketplace not found')
    return agent_marketplace

@router.post('/agent_marketplace/', response_model=AgentMarketplaceResponse)
def create_agent_marketplace(item: AgentMarketplaceCreate, db: Session = Depends(get_db)):
    """Create new agent_marketplace"""
    db_agent_marketplace = AgentMarketplace(**item.dict())
    db.add(db_agent_marketplace)
    db.commit()
    db.refresh(db_agent_marketplace)
    return db_agent_marketplace

@router.put('/agent_marketplace/{item_id}', response_model=AgentMarketplaceResponse)
def update_agent_marketplace(item_id: UUID, item: AgentMarketplaceUpdate, db: Session = Depends(get_db)):
    """Update agent_marketplace"""
    db_agent_marketplace = db.query(AgentMarketplace).filter(AgentMarketplace.id == item_id).first()
    if not db_agent_marketplace:
        raise HTTPException(status_code=404, detail='AgentMarketplace not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_marketplace, key, value)
    
    db.commit()
    db.refresh(db_agent_marketplace)
    return db_agent_marketplace

@router.delete('/agent_marketplace/{item_id}')
def delete_agent_marketplace(item_id: UUID, db: Session = Depends(get_db)):
    """Delete agent_marketplace"""
    db_agent_marketplace = db.query(AgentMarketplace).filter(AgentMarketplace.id == item_id).first()
    if not db_agent_marketplace:
        raise HTTPException(status_code=404, detail='AgentMarketplace not found')
    
    db.delete(db_agent_marketplace)
    db.commit()
    return {'message': 'AgentMarketplace deleted successfully'}

# ============================================================================
# EMPLOYEES ENDPOINTS
# ============================================================================

# Employees endpoints moved to platform routers

# ============================================================================
# TENANTS ENDPOINTS
# ============================================================================

# Tenants endpoints moved to platform routers

# ============================================================================
# ROLES ENDPOINTS
# ============================================================================

# Roles endpoints moved to platform routers

# ============================================================================
# PERMISSIONS ENDPOINTS
# ============================================================================

# Permissions endpoints moved to platform routers

# ============================================================================
# INTEGRATIONTEMPLATES ENDPOINTS
# ============================================================================

@router.get('/integration_templates/', response_model=List[IntegrationTemplatesResponse])
def get_integration_templates(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all integration_templates records"""
    integration_templates = db.query(IntegrationTemplates).offset(skip).limit(limit).all()
    return integration_templates

@router.get('/integration_templates/{item_id}', response_model=IntegrationTemplatesResponse)
def get_integration_templates_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get integration_templates by ID"""
    integration_templates = db.query(IntegrationTemplates).filter(IntegrationTemplates.id == item_id).first()
    if not integration_templates:
        raise HTTPException(status_code=404, detail='IntegrationTemplates not found')
    return integration_templates

@router.post('/integration_templates/', response_model=IntegrationTemplatesResponse)
def create_integration_templates(item: IntegrationTemplatesCreate, db: Session = Depends(get_db)):
    """Create new integration_templates"""
    db_integration_templates = IntegrationTemplates(**item.dict())
    db.add(db_integration_templates)
    db.commit()
    db.refresh(db_integration_templates)
    return db_integration_templates

@router.put('/integration_templates/{item_id}', response_model=IntegrationTemplatesResponse)
def update_integration_templates(item_id: UUID, item: IntegrationTemplatesUpdate, db: Session = Depends(get_db)):
    """Update integration_templates"""
    db_integration_templates = db.query(IntegrationTemplates).filter(IntegrationTemplates.id == item_id).first()
    if not db_integration_templates:
        raise HTTPException(status_code=404, detail='IntegrationTemplates not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_integration_templates, key, value)
    
    db.commit()
    db.refresh(db_integration_templates)
    return db_integration_templates

@router.delete('/integration_templates/{item_id}')
def delete_integration_templates(item_id: UUID, db: Session = Depends(get_db)):
    """Delete integration_templates"""
    db_integration_templates = db.query(IntegrationTemplates).filter(IntegrationTemplates.id == item_id).first()
    if not db_integration_templates:
        raise HTTPException(status_code=404, detail='IntegrationTemplates not found')
    
    db.delete(db_integration_templates)
    db.commit()
    return {'message': 'IntegrationTemplates deleted successfully'}

# ============================================================================
# ENVIRONMENTS ENDPOINTS
# ============================================================================

@router.get('/environments/', response_model=List[EnvironmentsResponse])
def get_environments(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all environments records"""
    environments = db.query(Environments).offset(skip).limit(limit).all()
    return environments

@router.get('/environments/{item_id}', response_model=EnvironmentsResponse)
def get_environments_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get environments by ID"""
    environments = db.query(Environments).filter(Environments.environment_id == item_id).first()
    if not environments:
        raise HTTPException(status_code=404, detail='Environments not found')
    return environments

@router.post('/environments/', response_model=EnvironmentsResponse)
def create_environments(item: EnvironmentsCreate, db: Session = Depends(get_db)):
    """Create new environments"""
    db_environments = Environments(**item.dict())
    db.add(db_environments)
    db.commit()
    db.refresh(db_environments)
    return db_environments

@router.put('/environments/{item_id}', response_model=EnvironmentsResponse)
def update_environments(item_id: UUID, item: EnvironmentsUpdate, db: Session = Depends(get_db)):
    """Update environments"""
    db_environments = db.query(Environments).filter(Environments.environment_id == item_id).first()
    if not db_environments:
        raise HTTPException(status_code=404, detail='Environments not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_environments, key, value)
    
    db.commit()
    db.refresh(db_environments)
    return db_environments

@router.delete('/environments/{item_id}')
def delete_environments(item_id: UUID, db: Session = Depends(get_db)):
    """Delete environments"""
    db_environments = db.query(Environments).filter(Environments.environment_id == item_id).first()
    if not db_environments:
        raise HTTPException(status_code=404, detail='Environments not found')
    
    db.delete(db_environments)
    db.commit()
    return {'message': 'Environments deleted successfully'}

# ============================================================================
# DEPLOYMENTPIPELINES ENDPOINTS
# ============================================================================

@router.get('/deployment_pipelines/', response_model=List[DeploymentPipelinesResponse])
def get_deployment_pipelines(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all deployment_pipelines records"""
    deployment_pipelines = db.query(DeploymentPipelines).offset(skip).limit(limit).all()
    return deployment_pipelines

@router.get('/deployment_pipelines/{item_id}', response_model=DeploymentPipelinesResponse)
def get_deployment_pipelines_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get deployment_pipelines by ID"""
    deployment_pipelines = db.query(DeploymentPipelines).filter(DeploymentPipelines.pipeline_id == item_id).first()
    if not deployment_pipelines:
        raise HTTPException(status_code=404, detail='DeploymentPipelines not found')
    return deployment_pipelines

@router.post('/deployment_pipelines/', response_model=DeploymentPipelinesResponse)
def create_deployment_pipelines(item: DeploymentPipelinesCreate, db: Session = Depends(get_db)):
    """Create new deployment_pipelines"""
    db_deployment_pipelines = DeploymentPipelines(**item.dict())
    db.add(db_deployment_pipelines)
    db.commit()
    db.refresh(db_deployment_pipelines)
    return db_deployment_pipelines

@router.put('/deployment_pipelines/{item_id}', response_model=DeploymentPipelinesResponse)
def update_deployment_pipelines(item_id: UUID, item: DeploymentPipelinesUpdate, db: Session = Depends(get_db)):
    """Update deployment_pipelines"""
    db_deployment_pipelines = db.query(DeploymentPipelines).filter(DeploymentPipelines.pipeline_id == item_id).first()
    if not db_deployment_pipelines:
        raise HTTPException(status_code=404, detail='DeploymentPipelines not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_deployment_pipelines, key, value)
    
    db.commit()
    db.refresh(db_deployment_pipelines)
    return db_deployment_pipelines

@router.delete('/deployment_pipelines/{item_id}')
def delete_deployment_pipelines(item_id: UUID, db: Session = Depends(get_db)):
    """Delete deployment_pipelines"""
    db_deployment_pipelines = db.query(DeploymentPipelines).filter(DeploymentPipelines.pipeline_id == item_id).first()
    if not db_deployment_pipelines:
        raise HTTPException(status_code=404, detail='DeploymentPipelines not found')
    
    db.delete(db_deployment_pipelines)
    db.commit()
    return {'message': 'DeploymentPipelines deleted successfully'}

# ============================================================================
# AGENTCONFIGURATIONSTRATEGYOVERRIDES ENDPOINTS
# ============================================================================

@router.get('/agent_configuration_strategy_overrides/', response_model=List[AgentConfigurationStrategyOverridesResponse])
def get_agent_configuration_strategy_overrides(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all agent_configuration_strategy_overrides records"""
    agent_configuration_strategy_overrides = db.query(AgentConfigurationStrategyOverrides).offset(skip).limit(limit).all()
    return agent_configuration_strategy_overrides

@router.get('/agent_configuration_strategy_overrides/{item_id}', response_model=AgentConfigurationStrategyOverridesResponse)
def get_agent_configuration_strategy_overrides_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get agent_configuration_strategy_overrides by ID"""
    agent_configuration_strategy_overrides = db.query(AgentConfigurationStrategyOverrides).filter(AgentConfigurationStrategyOverrides.id == item_id).first()
    if not agent_configuration_strategy_overrides:
        raise HTTPException(status_code=404, detail='AgentConfigurationStrategyOverrides not found')
    return agent_configuration_strategy_overrides

@router.post('/agent_configuration_strategy_overrides/', response_model=AgentConfigurationStrategyOverridesResponse)
def create_agent_configuration_strategy_overrides(item: AgentConfigurationStrategyOverridesCreate, db: Session = Depends(get_db)):
    """Create new agent_configuration_strategy_overrides"""
    db_agent_configuration_strategy_overrides = AgentConfigurationStrategyOverrides(**item.dict())
    db.add(db_agent_configuration_strategy_overrides)
    db.commit()
    db.refresh(db_agent_configuration_strategy_overrides)
    return db_agent_configuration_strategy_overrides

@router.put('/agent_configuration_strategy_overrides/{item_id}', response_model=AgentConfigurationStrategyOverridesResponse)
def update_agent_configuration_strategy_overrides(item_id: UUID, item: AgentConfigurationStrategyOverridesUpdate, db: Session = Depends(get_db)):
    """Update agent_configuration_strategy_overrides"""
    db_agent_configuration_strategy_overrides = db.query(AgentConfigurationStrategyOverrides).filter(AgentConfigurationStrategyOverrides.id == item_id).first()
    if not db_agent_configuration_strategy_overrides:
        raise HTTPException(status_code=404, detail='AgentConfigurationStrategyOverrides not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_configuration_strategy_overrides, key, value)
    
    db.commit()
    db.refresh(db_agent_configuration_strategy_overrides)
    return db_agent_configuration_strategy_overrides

@router.delete('/agent_configuration_strategy_overrides/{item_id}')
def delete_agent_configuration_strategy_overrides(item_id: UUID, db: Session = Depends(get_db)):
    """Delete agent_configuration_strategy_overrides"""
    db_agent_configuration_strategy_overrides = db.query(AgentConfigurationStrategyOverrides).filter(AgentConfigurationStrategyOverrides.id == item_id).first()
    if not db_agent_configuration_strategy_overrides:
        raise HTTPException(status_code=404, detail='AgentConfigurationStrategyOverrides not found')
    
    db.delete(db_agent_configuration_strategy_overrides)
    db.commit()
    return {'message': 'AgentConfigurationStrategyOverrides deleted successfully'}

# ============================================================================
# AGENTPRICING ENDPOINTS
# ============================================================================

@router.get('/agent_pricing/', response_model=List[AgentPricingResponse])
def get_agent_pricing(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all agent_pricing records"""
    agent_pricing = db.query(AgentPricing).offset(skip).limit(limit).all()
    return agent_pricing

@router.get('/agent_pricing/{item_id}', response_model=AgentPricingResponse)
def get_agent_pricing_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get agent_pricing by ID"""
    agent_pricing = db.query(AgentPricing).filter(AgentPricing.id == item_id).first()
    if not agent_pricing:
        raise HTTPException(status_code=404, detail='AgentPricing not found')
    return agent_pricing

@router.post('/agent_pricing/', response_model=AgentPricingResponse)
def create_agent_pricing(item: AgentPricingCreate, db: Session = Depends(get_db)):
    """Create new agent_pricing"""
    db_agent_pricing = AgentPricing(**item.dict())
    db.add(db_agent_pricing)
    db.commit()
    db.refresh(db_agent_pricing)
    return db_agent_pricing

@router.put('/agent_pricing/{item_id}', response_model=AgentPricingResponse)
def update_agent_pricing(item_id: UUID, item: AgentPricingUpdate, db: Session = Depends(get_db)):
    """Update agent_pricing"""
    db_agent_pricing = db.query(AgentPricing).filter(AgentPricing.id == item_id).first()
    if not db_agent_pricing:
        raise HTTPException(status_code=404, detail='AgentPricing not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_agent_pricing, key, value)
    
    db.commit()
    db.refresh(db_agent_pricing)
    return db_agent_pricing

@router.delete('/agent_pricing/{item_id}')
def delete_agent_pricing(item_id: UUID, db: Session = Depends(get_db)):
    """Delete agent_pricing"""
    db_agent_pricing = db.query(AgentPricing).filter(AgentPricing.id == item_id).first()
    if not db_agent_pricing:
        raise HTTPException(status_code=404, detail='AgentPricing not found')
    
    db.delete(db_agent_pricing)
    db.commit()
    return {'message': 'AgentPricing deleted successfully'}

# ============================================================================
# CUSTOMERCONFIGURATIONOVERRIDES ENDPOINTS
# ============================================================================

@router.get('/customer_configuration_overrides/', response_model=List[CustomerConfigurationOverridesResponse])
def get_customer_configuration_overrides(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all customer_configuration_overrides records"""
    customer_configuration_overrides = db.query(CustomerConfigurationOverrides).offset(skip).limit(limit).all()
    return customer_configuration_overrides

@router.get('/customer_configuration_overrides/{item_id}', response_model=CustomerConfigurationOverridesResponse)
def get_customer_configuration_overrides_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get customer_configuration_overrides by ID"""
    customer_configuration_overrides = db.query(CustomerConfigurationOverrides).filter(CustomerConfigurationOverrides.id == item_id).first()
    if not customer_configuration_overrides:
        raise HTTPException(status_code=404, detail='CustomerConfigurationOverrides not found')
    return customer_configuration_overrides

@router.post('/customer_configuration_overrides/', response_model=CustomerConfigurationOverridesResponse)
def create_customer_configuration_overrides(item: CustomerConfigurationOverridesCreate, db: Session = Depends(get_db)):
    """Create new customer_configuration_overrides"""
    db_customer_configuration_overrides = CustomerConfigurationOverrides(**item.dict())
    db.add(db_customer_configuration_overrides)
    db.commit()
    db.refresh(db_customer_configuration_overrides)
    return db_customer_configuration_overrides

@router.put('/customer_configuration_overrides/{item_id}', response_model=CustomerConfigurationOverridesResponse)
def update_customer_configuration_overrides(item_id: UUID, item: CustomerConfigurationOverridesUpdate, db: Session = Depends(get_db)):
    """Update customer_configuration_overrides"""
    db_customer_configuration_overrides = db.query(CustomerConfigurationOverrides).filter(CustomerConfigurationOverrides.id == item_id).first()
    if not db_customer_configuration_overrides:
        raise HTTPException(status_code=404, detail='CustomerConfigurationOverrides not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_customer_configuration_overrides, key, value)
    
    db.commit()
    db.refresh(db_customer_configuration_overrides)
    return db_customer_configuration_overrides

@router.delete('/customer_configuration_overrides/{item_id}')
def delete_customer_configuration_overrides(item_id: UUID, db: Session = Depends(get_db)):
    """Delete customer_configuration_overrides"""
    db_customer_configuration_overrides = db.query(CustomerConfigurationOverrides).filter(CustomerConfigurationOverrides.id == item_id).first()
    if not db_customer_configuration_overrides:
        raise HTTPException(status_code=404, detail='CustomerConfigurationOverrides not found')
    
    db.delete(db_customer_configuration_overrides)
    db.commit()
    return {'message': 'CustomerConfigurationOverrides deleted successfully'}

# ============================================================================
# DEPLOYMENTAPPROVALS ENDPOINTS
# ============================================================================

@router.get('/deployment_approvals/', response_model=List[DeploymentApprovalsResponse])
def get_deployment_approvals(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all deployment_approvals records"""
    deployment_approvals = db.query(DeploymentApprovals).offset(skip).limit(limit).all()
    return deployment_approvals

@router.get('/deployment_approvals/{item_id}', response_model=DeploymentApprovalsResponse)
def get_deployment_approvals_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get deployment_approvals by ID"""
    deployment_approvals = db.query(DeploymentApprovals).filter(DeploymentApprovals.approval_id == item_id).first()
    if not deployment_approvals:
        raise HTTPException(status_code=404, detail='DeploymentApprovals not found')
    return deployment_approvals

@router.post('/deployment_approvals/', response_model=DeploymentApprovalsResponse)
def create_deployment_approvals(item: DeploymentApprovalsCreate, db: Session = Depends(get_db)):
    """Create new deployment_approvals"""
    db_deployment_approvals = DeploymentApprovals(**item.dict())
    db.add(db_deployment_approvals)
    db.commit()
    db.refresh(db_deployment_approvals)
    return db_deployment_approvals

@router.put('/deployment_approvals/{item_id}', response_model=DeploymentApprovalsResponse)
def update_deployment_approvals(item_id: UUID, item: DeploymentApprovalsUpdate, db: Session = Depends(get_db)):
    """Update deployment_approvals"""
    db_deployment_approvals = db.query(DeploymentApprovals).filter(DeploymentApprovals.approval_id == item_id).first()
    if not db_deployment_approvals:
        raise HTTPException(status_code=404, detail='DeploymentApprovals not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_deployment_approvals, key, value)
    
    db.commit()
    db.refresh(db_deployment_approvals)
    return db_deployment_approvals

@router.delete('/deployment_approvals/{item_id}')
def delete_deployment_approvals(item_id: UUID, db: Session = Depends(get_db)):
    """Delete deployment_approvals"""
    db_deployment_approvals = db.query(DeploymentApprovals).filter(DeploymentApprovals.approval_id == item_id).first()
    if not db_deployment_approvals:
        raise HTTPException(status_code=404, detail='DeploymentApprovals not found')
    
    db.delete(db_deployment_approvals)
    db.commit()
    return {'message': 'DeploymentApprovals deleted successfully'}

# ============================================================================
# DEPLOYMENTHISTORY ENDPOINTS
# ============================================================================

@router.get('/deployment_history/', response_model=List[DeploymentHistoryResponse])
def get_deployment_history(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all deployment_history records"""
    deployment_history = db.query(DeploymentHistory).offset(skip).limit(limit).all()
    return deployment_history

@router.get('/deployment_history/{item_id}', response_model=DeploymentHistoryResponse)
def get_deployment_history_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get deployment_history by ID"""
    deployment_history = db.query(DeploymentHistory).filter(DeploymentHistory.deployment_id == item_id).first()
    if not deployment_history:
        raise HTTPException(status_code=404, detail='DeploymentHistory not found')
    return deployment_history

@router.post('/deployment_history/', response_model=DeploymentHistoryResponse)
def create_deployment_history(item: DeploymentHistoryCreate, db: Session = Depends(get_db)):
    """Create new deployment_history"""
    db_deployment_history = DeploymentHistory(**item.dict())
    db.add(db_deployment_history)
    db.commit()
    db.refresh(db_deployment_history)
    return db_deployment_history

@router.put('/deployment_history/{item_id}', response_model=DeploymentHistoryResponse)
def update_deployment_history(item_id: UUID, item: DeploymentHistoryUpdate, db: Session = Depends(get_db)):
    """Update deployment_history"""
    db_deployment_history = db.query(DeploymentHistory).filter(DeploymentHistory.deployment_id == item_id).first()
    if not db_deployment_history:
        raise HTTPException(status_code=404, detail='DeploymentHistory not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_deployment_history, key, value)
    
    db.commit()
    db.refresh(db_deployment_history)
    return db_deployment_history

@router.delete('/deployment_history/{item_id}')
def delete_deployment_history(item_id: UUID, db: Session = Depends(get_db)):
    """Delete deployment_history"""
    db_deployment_history = db.query(DeploymentHistory).filter(DeploymentHistory.deployment_id == item_id).first()
    if not db_deployment_history:
        raise HTTPException(status_code=404, detail='DeploymentHistory not found')
    
    db.delete(db_deployment_history)
    db.commit()
    return {'message': 'DeploymentHistory deleted successfully'}

# ============================================================================
# DYNAMICCONFIGURATIONVALUES ENDPOINTS
# ============================================================================

@router.get('/dynamic_configuration_values/', response_model=List[DynamicConfigurationValuesResponse])
def get_dynamic_configuration_values(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all dynamic_configuration_values records"""
    dynamic_configuration_values = db.query(DynamicConfigurationValues).offset(skip).limit(limit).all()
    return dynamic_configuration_values

@router.get('/dynamic_configuration_values/{item_id}', response_model=DynamicConfigurationValuesResponse)
def get_dynamic_configuration_values_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get dynamic_configuration_values by ID"""
    dynamic_configuration_values = db.query(DynamicConfigurationValues).filter(DynamicConfigurationValues.id == item_id).first()
    if not dynamic_configuration_values:
        raise HTTPException(status_code=404, detail='DynamicConfigurationValues not found')
    return dynamic_configuration_values

@router.post('/dynamic_configuration_values/', response_model=DynamicConfigurationValuesResponse)
def create_dynamic_configuration_values(item: DynamicConfigurationValuesCreate, db: Session = Depends(get_db)):
    """Create new dynamic_configuration_values"""
    db_dynamic_configuration_values = DynamicConfigurationValues(**item.dict())
    db.add(db_dynamic_configuration_values)
    db.commit()
    db.refresh(db_dynamic_configuration_values)
    return db_dynamic_configuration_values

@router.put('/dynamic_configuration_values/{item_id}', response_model=DynamicConfigurationValuesResponse)
def update_dynamic_configuration_values(item_id: UUID, item: DynamicConfigurationValuesUpdate, db: Session = Depends(get_db)):
    """Update dynamic_configuration_values"""
    db_dynamic_configuration_values = db.query(DynamicConfigurationValues).filter(DynamicConfigurationValues.id == item_id).first()
    if not db_dynamic_configuration_values:
        raise HTTPException(status_code=404, detail='DynamicConfigurationValues not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_dynamic_configuration_values, key, value)
    
    db.commit()
    db.refresh(db_dynamic_configuration_values)
    return db_dynamic_configuration_values

@router.delete('/dynamic_configuration_values/{item_id}')
def delete_dynamic_configuration_values(item_id: UUID, db: Session = Depends(get_db)):
    """Delete dynamic_configuration_values"""
    db_dynamic_configuration_values = db.query(DynamicConfigurationValues).filter(DynamicConfigurationValues.id == item_id).first()
    if not db_dynamic_configuration_values:
        raise HTTPException(status_code=404, detail='DynamicConfigurationValues not found')
    
    db.delete(db_dynamic_configuration_values)
    db.commit()
    return {'message': 'DynamicConfigurationValues deleted successfully'}

# ============================================================================
# EMPLOYEEPERMISSIONOVERRIDES ENDPOINTS
# ============================================================================

@router.get('/employee_permission_overrides/', response_model=List[EmployeePermissionOverridesResponse])
def get_employee_permission_overrides(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all employee_permission_overrides records"""
    employee_permission_overrides = db.query(EmployeePermissionOverrides).offset(skip).limit(limit).all()
    return employee_permission_overrides

@router.get('/employee_permission_overrides/{item_id}', response_model=EmployeePermissionOverridesResponse)
def get_employee_permission_overrides_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get employee_permission_overrides by ID"""
    employee_permission_overrides = db.query(EmployeePermissionOverrides).filter(EmployeePermissionOverrides.id == item_id).first()
    if not employee_permission_overrides:
        raise HTTPException(status_code=404, detail='EmployeePermissionOverrides not found')
    return employee_permission_overrides

@router.post('/employee_permission_overrides/', response_model=EmployeePermissionOverridesResponse)
def create_employee_permission_overrides(item: EmployeePermissionOverridesCreate, db: Session = Depends(get_db)):
    """Create new employee_permission_overrides"""
    db_employee_permission_overrides = EmployeePermissionOverrides(**item.dict())
    db.add(db_employee_permission_overrides)
    db.commit()
    db.refresh(db_employee_permission_overrides)
    return db_employee_permission_overrides

@router.put('/employee_permission_overrides/{item_id}', response_model=EmployeePermissionOverridesResponse)
def update_employee_permission_overrides(item_id: UUID, item: EmployeePermissionOverridesUpdate, db: Session = Depends(get_db)):
    """Update employee_permission_overrides"""
    db_employee_permission_overrides = db.query(EmployeePermissionOverrides).filter(EmployeePermissionOverrides.id == item_id).first()
    if not db_employee_permission_overrides:
        raise HTTPException(status_code=404, detail='EmployeePermissionOverrides not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_employee_permission_overrides, key, value)
    
    db.commit()
    db.refresh(db_employee_permission_overrides)
    return db_employee_permission_overrides

@router.delete('/employee_permission_overrides/{item_id}')
def delete_employee_permission_overrides(item_id: UUID, db: Session = Depends(get_db)):
    """Delete employee_permission_overrides"""
    db_employee_permission_overrides = db.query(EmployeePermissionOverrides).filter(EmployeePermissionOverrides.id == item_id).first()
    if not db_employee_permission_overrides:
        raise HTTPException(status_code=404, detail='EmployeePermissionOverrides not found')
    
    db.delete(db_employee_permission_overrides)
    db.commit()
    return {'message': 'EmployeePermissionOverrides deleted successfully'}

# ============================================================================
# EMPLOYEEROLE ENDPOINTS
# ============================================================================

@router.get('/employee_roles/', response_model=List[EmployeeRoleResponse])
def get_employee_roles(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all employee_roles records"""
    employee_roles = db.query(EmployeeRole).offset(skip).limit(limit).all()
    return employee_roles

@router.get('/employee_roles/{item_id}', response_model=EmployeeRoleResponse)
def get_employee_roles_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get employee_roles by ID"""
    employee_roles = db.query(EmployeeRole).filter(EmployeeRole.id == item_id).first()
    if not employee_roles:
        raise HTTPException(status_code=404, detail='EmployeeRole not found')
    return employee_roles

@router.post('/employee_roles/', response_model=EmployeeRoleResponse)
def create_employee_roles(item: EmployeeRoleCreate, db: Session = Depends(get_db)):
    """Create new employee_roles"""
    db_employee_roles = EmployeeRole(**item.dict())
    db.add(db_employee_roles)
    db.commit()
    db.refresh(db_employee_roles)
    return db_employee_roles

@router.put('/employee_roles/{item_id}', response_model=EmployeeRoleResponse)
def update_employee_roles(item_id: UUID, item: EmployeeRoleUpdate, db: Session = Depends(get_db)):
    """Update employee_roles"""
    db_employee_roles = db.query(EmployeeRole).filter(EmployeeRole.id == item_id).first()
    if not db_employee_roles:
        raise HTTPException(status_code=404, detail='EmployeeRole not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_employee_roles, key, value)
    
    db.commit()
    db.refresh(db_employee_roles)
    return db_employee_roles

@router.delete('/employee_roles/{item_id}')
def delete_employee_roles(item_id: UUID, db: Session = Depends(get_db)):
    """Delete employee_roles"""
    db_employee_roles = db.query(EmployeeRole).filter(EmployeeRole.id == item_id).first()
    if not db_employee_roles:
        raise HTTPException(status_code=404, detail='EmployeeRole not found')
    
    db.delete(db_employee_roles)
    db.commit()
    return {'message': 'EmployeeRole deleted successfully'}

# ============================================================================
# ENVIRONMENTCONFIGURATIONVALUES ENDPOINTS
# ============================================================================

@router.get('/environment_configuration_values/', response_model=List[EnvironmentConfigurationValuesResponse])
def get_environment_configuration_values(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all environment_configuration_values records"""
    environment_configuration_values = db.query(EnvironmentConfigurationValues).offset(skip).limit(limit).all()
    return environment_configuration_values

@router.get('/environment_configuration_values/{item_id}', response_model=EnvironmentConfigurationValuesResponse)
def get_environment_configuration_values_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get environment_configuration_values by ID"""
    environment_configuration_values = db.query(EnvironmentConfigurationValues).filter(EnvironmentConfigurationValues.id == item_id).first()
    if not environment_configuration_values:
        raise HTTPException(status_code=404, detail='EnvironmentConfigurationValues not found')
    return environment_configuration_values

@router.post('/environment_configuration_values/', response_model=EnvironmentConfigurationValuesResponse)
def create_environment_configuration_values(item: EnvironmentConfigurationValuesCreate, db: Session = Depends(get_db)):
    """Create new environment_configuration_values"""
    db_environment_configuration_values = EnvironmentConfigurationValues(**item.dict())
    db.add(db_environment_configuration_values)
    db.commit()
    db.refresh(db_environment_configuration_values)
    return db_environment_configuration_values

@router.put('/environment_configuration_values/{item_id}', response_model=EnvironmentConfigurationValuesResponse)
def update_environment_configuration_values(item_id: UUID, item: EnvironmentConfigurationValuesUpdate, db: Session = Depends(get_db)):
    """Update environment_configuration_values"""
    db_environment_configuration_values = db.query(EnvironmentConfigurationValues).filter(EnvironmentConfigurationValues.id == item_id).first()
    if not db_environment_configuration_values:
        raise HTTPException(status_code=404, detail='EnvironmentConfigurationValues not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_environment_configuration_values, key, value)
    
    db.commit()
    db.refresh(db_environment_configuration_values)
    return db_environment_configuration_values

@router.delete('/environment_configuration_values/{item_id}')
def delete_environment_configuration_values(item_id: UUID, db: Session = Depends(get_db)):
    """Delete environment_configuration_values"""
    db_environment_configuration_values = db.query(EnvironmentConfigurationValues).filter(EnvironmentConfigurationValues.id == item_id).first()
    if not db_environment_configuration_values:
        raise HTTPException(status_code=404, detail='EnvironmentConfigurationValues not found')
    
    db.delete(db_environment_configuration_values)
    db.commit()
    return {'message': 'EnvironmentConfigurationValues deleted successfully'}

# ============================================================================
# ENVIRONMENTRESOURCES ENDPOINTS
# ============================================================================

@router.get('/environment_resources/', response_model=List[EnvironmentResourcesResponse])
def get_environment_resources(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all environment_resources records"""
    environment_resources = db.query(EnvironmentResources).offset(skip).limit(limit).all()
    return environment_resources

@router.get('/environment_resources/{item_id}', response_model=EnvironmentResourcesResponse)
def get_environment_resources_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get environment_resources by ID"""
    environment_resources = db.query(EnvironmentResources).filter(EnvironmentResources.resource_id == item_id).first()
    if not environment_resources:
        raise HTTPException(status_code=404, detail='EnvironmentResources not found')
    return environment_resources

@router.post('/environment_resources/', response_model=EnvironmentResourcesResponse)
def create_environment_resources(item: EnvironmentResourcesCreate, db: Session = Depends(get_db)):
    """Create new environment_resources"""
    db_environment_resources = EnvironmentResources(**item.dict())
    db.add(db_environment_resources)
    db.commit()
    db.refresh(db_environment_resources)
    return db_environment_resources

@router.put('/environment_resources/{item_id}', response_model=EnvironmentResourcesResponse)
def update_environment_resources(item_id: UUID, item: EnvironmentResourcesUpdate, db: Session = Depends(get_db)):
    """Update environment_resources"""
    db_environment_resources = db.query(EnvironmentResources).filter(EnvironmentResources.resource_id == item_id).first()
    if not db_environment_resources:
        raise HTTPException(status_code=404, detail='EnvironmentResources not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_environment_resources, key, value)
    
    db.commit()
    db.refresh(db_environment_resources)
    return db_environment_resources

@router.delete('/environment_resources/{item_id}')
def delete_environment_resources(item_id: UUID, db: Session = Depends(get_db)):
    """Delete environment_resources"""
    db_environment_resources = db.query(EnvironmentResources).filter(EnvironmentResources.resource_id == item_id).first()
    if not db_environment_resources:
        raise HTTPException(status_code=404, detail='EnvironmentResources not found')
    
    db.delete(db_environment_resources)
    db.commit()
    return {'message': 'EnvironmentResources deleted successfully'}

# ============================================================================
# INTEGRATIONTEMPLATEVERSIONS ENDPOINTS
# ============================================================================

@router.get('/integration_template_versions/', response_model=List[IntegrationTemplateVersionsResponse])
def get_integration_template_versions(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all integration_template_versions records"""
    integration_template_versions = db.query(IntegrationTemplateVersions).offset(skip).limit(limit).all()
    return integration_template_versions

@router.get('/integration_template_versions/{item_id}', response_model=IntegrationTemplateVersionsResponse)
def get_integration_template_versions_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get integration_template_versions by ID"""
    integration_template_versions = db.query(IntegrationTemplateVersions).filter(IntegrationTemplateVersions.id == item_id).first()
    if not integration_template_versions:
        raise HTTPException(status_code=404, detail='IntegrationTemplateVersions not found')
    return integration_template_versions

@router.post('/integration_template_versions/', response_model=IntegrationTemplateVersionsResponse)
def create_integration_template_versions(item: IntegrationTemplateVersionsCreate, db: Session = Depends(get_db)):
    """Create new integration_template_versions"""
    db_integration_template_versions = IntegrationTemplateVersions(**item.dict())
    db.add(db_integration_template_versions)
    db.commit()
    db.refresh(db_integration_template_versions)
    return db_integration_template_versions

@router.put('/integration_template_versions/{item_id}', response_model=IntegrationTemplateVersionsResponse)
def update_integration_template_versions(item_id: UUID, item: IntegrationTemplateVersionsUpdate, db: Session = Depends(get_db)):
    """Update integration_template_versions"""
    db_integration_template_versions = db.query(IntegrationTemplateVersions).filter(IntegrationTemplateVersions.id == item_id).first()
    if not db_integration_template_versions:
        raise HTTPException(status_code=404, detail='IntegrationTemplateVersions not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_integration_template_versions, key, value)
    
    db.commit()
    db.refresh(db_integration_template_versions)
    return db_integration_template_versions

@router.delete('/integration_template_versions/{item_id}')
def delete_integration_template_versions(item_id: UUID, db: Session = Depends(get_db)):
    """Delete integration_template_versions"""
    db_integration_template_versions = db.query(IntegrationTemplateVersions).filter(IntegrationTemplateVersions.id == item_id).first()
    if not db_integration_template_versions:
        raise HTTPException(status_code=404, detail='IntegrationTemplateVersions not found')
    
    db.delete(db_integration_template_versions)
    db.commit()
    return {'message': 'IntegrationTemplateVersions deleted successfully'}

# ============================================================================
# INTEGRATIONTYPES ENDPOINTS
# ============================================================================

@router.get('/integration_types/', response_model=List[IntegrationTypesResponse])
def get_integration_types(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all integration_types records"""
    integration_types = db.query(IntegrationTypes).offset(skip).limit(limit).all()
    return integration_types

@router.get('/integration_types/{item_id}', response_model=IntegrationTypesResponse)
def get_integration_types_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get integration_types by ID"""
    integration_types = db.query(IntegrationTypes).filter(IntegrationTypes.id == item_id).first()
    if not integration_types:
        raise HTTPException(status_code=404, detail='IntegrationTypes not found')
    return integration_types

@router.post('/integration_types/', response_model=IntegrationTypesResponse)
def create_integration_types(item: IntegrationTypesCreate, db: Session = Depends(get_db)):
    """Create new integration_types"""
    db_integration_types = IntegrationTypes(**item.dict())
    db.add(db_integration_types)
    db.commit()
    db.refresh(db_integration_types)
    return db_integration_types

@router.put('/integration_types/{item_id}', response_model=IntegrationTypesResponse)
def update_integration_types(item_id: UUID, item: IntegrationTypesUpdate, db: Session = Depends(get_db)):
    """Update integration_types"""
    db_integration_types = db.query(IntegrationTypes).filter(IntegrationTypes.id == item_id).first()
    if not db_integration_types:
        raise HTTPException(status_code=404, detail='IntegrationTypes not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_integration_types, key, value)
    
    db.commit()
    db.refresh(db_integration_types)
    return db_integration_types

@router.delete('/integration_types/{item_id}')
def delete_integration_types(item_id: UUID, db: Session = Depends(get_db)):
    """Delete integration_types"""
    db_integration_types = db.query(IntegrationTypes).filter(IntegrationTypes.id == item_id).first()
    if not db_integration_types:
        raise HTTPException(status_code=404, detail='IntegrationTypes not found')
    
    db.delete(db_integration_types)
    db.commit()
    return {'message': 'IntegrationTypes deleted successfully'}

# ============================================================================
# ROLEPERMISSION ENDPOINTS
# ============================================================================

@router.get('/role_permissions/', response_model=List[RolePermissionResponse])
def get_role_permissions(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all role_permissions records"""
    role_permissions = db.query(RolePermission).offset(skip).limit(limit).all()
    return role_permissions

@router.get('/role_permissions/{item_id}', response_model=RolePermissionResponse)
def get_role_permissions_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get role_permissions by ID"""
    role_permissions = db.query(RolePermission).filter(RolePermission.id == item_id).first()
    if not role_permissions:
        raise HTTPException(status_code=404, detail='RolePermission not found')
    return role_permissions

@router.post('/role_permissions/', response_model=RolePermissionResponse)
def create_role_permissions(item: RolePermissionCreate, db: Session = Depends(get_db)):
    """Create new role_permissions"""
    db_role_permissions = RolePermission(**item.dict())
    db.add(db_role_permissions)
    db.commit()
    db.refresh(db_role_permissions)
    return db_role_permissions

@router.put('/role_permissions/{item_id}', response_model=RolePermissionResponse)
def update_role_permissions(item_id: UUID, item: RolePermissionUpdate, db: Session = Depends(get_db)):
    """Update role_permissions"""
    db_role_permissions = db.query(RolePermission).filter(RolePermission.id == item_id).first()
    if not db_role_permissions:
        raise HTTPException(status_code=404, detail='RolePermission not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_role_permissions, key, value)
    
    db.commit()
    db.refresh(db_role_permissions)
    return db_role_permissions

@router.delete('/role_permissions/{item_id}')
def delete_role_permissions(item_id: UUID, db: Session = Depends(get_db)):
    """Delete role_permissions"""
    db_role_permissions = db.query(RolePermission).filter(RolePermission.id == item_id).first()
    if not db_role_permissions:
        raise HTTPException(status_code=404, detail='RolePermission not found')
    
    db.delete(db_role_permissions)
    db.commit()
    return {'message': 'RolePermission deleted successfully'}

# ============================================================================
# SCHEMAMETADATA ENDPOINTS
# ============================================================================

@router.get('/schema_metadata/', response_model=List[SchemaMetadataResponse])
def get_schema_metadata(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all schema_metadata records"""
    schema_metadata = db.query(SchemaMetadata).offset(skip).limit(limit).all()
    return schema_metadata

@router.get('/schema_metadata/{item_id}', response_model=SchemaMetadataResponse)
def get_schema_metadata_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get schema_metadata by ID"""
    schema_metadata = db.query(SchemaMetadata).filter(SchemaMetadata.id == item_id).first()
    if not schema_metadata:
        raise HTTPException(status_code=404, detail='SchemaMetadata not found')
    return schema_metadata

@router.post('/schema_metadata/', response_model=SchemaMetadataResponse)
def create_schema_metadata(item: SchemaMetadataCreate, db: Session = Depends(get_db)):
    """Create new schema_metadata"""
    db_schema_metadata = SchemaMetadata(**item.dict())
    db.add(db_schema_metadata)
    db.commit()
    db.refresh(db_schema_metadata)
    return db_schema_metadata

@router.put('/schema_metadata/{item_id}', response_model=SchemaMetadataResponse)
def update_schema_metadata(item_id: UUID, item: SchemaMetadataUpdate, db: Session = Depends(get_db)):
    """Update schema_metadata"""
    db_schema_metadata = db.query(SchemaMetadata).filter(SchemaMetadata.id == item_id).first()
    if not db_schema_metadata:
        raise HTTPException(status_code=404, detail='SchemaMetadata not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_schema_metadata, key, value)
    
    db.commit()
    db.refresh(db_schema_metadata)
    return db_schema_metadata

@router.delete('/schema_metadata/{item_id}')
def delete_schema_metadata(item_id: UUID, db: Session = Depends(get_db)):
    """Delete schema_metadata"""
    db_schema_metadata = db.query(SchemaMetadata).filter(SchemaMetadata.id == item_id).first()
    if not db_schema_metadata:
        raise HTTPException(status_code=404, detail='SchemaMetadata not found')
    
    db.delete(db_schema_metadata)
    db.commit()
    return {'message': 'SchemaMetadata deleted successfully'}

# ============================================================================
# TENANTAGENTSUBSCRIPTION ENDPOINTS
# ============================================================================

@router.get('/tenant_agent_subscriptions/', response_model=List[TenantAgentSubscriptionResponse])
def get_tenant_agent_subscriptions(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all tenant_agent_subscriptions records"""
    tenant_agent_subscriptions = db.query(TenantAgentSubscription).offset(skip).limit(limit).all()
    return tenant_agent_subscriptions

@router.get('/tenant_agent_subscriptions/{item_id}', response_model=TenantAgentSubscriptionResponse)
def get_tenant_agent_subscriptions_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get tenant_agent_subscriptions by ID"""
    tenant_agent_subscriptions = db.query(TenantAgentSubscription).filter(TenantAgentSubscription.id == item_id).first()
    if not tenant_agent_subscriptions:
        raise HTTPException(status_code=404, detail='TenantAgentSubscription not found')
    return tenant_agent_subscriptions

@router.post('/tenant_agent_subscriptions/', response_model=TenantAgentSubscriptionResponse)
def create_tenant_agent_subscriptions(item: TenantAgentSubscriptionCreate, db: Session = Depends(get_db)):
    """Create new tenant_agent_subscriptions"""
    db_tenant_agent_subscriptions = TenantAgentSubscription(**item.dict())
    db.add(db_tenant_agent_subscriptions)
    db.commit()
    db.refresh(db_tenant_agent_subscriptions)
    return db_tenant_agent_subscriptions

@router.put('/tenant_agent_subscriptions/{item_id}', response_model=TenantAgentSubscriptionResponse)
def update_tenant_agent_subscriptions(item_id: UUID, item: TenantAgentSubscriptionUpdate, db: Session = Depends(get_db)):
    """Update tenant_agent_subscriptions"""
    db_tenant_agent_subscriptions = db.query(TenantAgentSubscription).filter(TenantAgentSubscription.id == item_id).first()
    if not db_tenant_agent_subscriptions:
        raise HTTPException(status_code=404, detail='TenantAgentSubscription not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_tenant_agent_subscriptions, key, value)
    
    db.commit()
    db.refresh(db_tenant_agent_subscriptions)
    return db_tenant_agent_subscriptions

@router.delete('/tenant_agent_subscriptions/{item_id}')
def delete_tenant_agent_subscriptions(item_id: UUID, db: Session = Depends(get_db)):
    """Delete tenant_agent_subscriptions"""
    db_tenant_agent_subscriptions = db.query(TenantAgentSubscription).filter(TenantAgentSubscription.id == item_id).first()
    if not db_tenant_agent_subscriptions:
        raise HTTPException(status_code=404, detail='TenantAgentSubscription not found')
    
    db.delete(db_tenant_agent_subscriptions)
    db.commit()
    return {'message': 'TenantAgentSubscription deleted successfully'}

# ============================================================================
# TRAITCONFIGURATIONTEMPLATES ENDPOINTS
# ============================================================================

@router.get('/trait_configuration_templates/', response_model=List[TraitConfigurationTemplatesResponse])
def get_trait_configuration_templates(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all trait_configuration_templates records"""
    trait_configuration_templates = db.query(TraitConfigurationTemplates).offset(skip).limit(limit).all()
    return trait_configuration_templates

@router.get('/trait_configuration_templates/{item_id}', response_model=TraitConfigurationTemplatesResponse)
def get_trait_configuration_templates_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get trait_configuration_templates by ID"""
    trait_configuration_templates = db.query(TraitConfigurationTemplates).filter(TraitConfigurationTemplates.id == item_id).first()
    if not trait_configuration_templates:
        raise HTTPException(status_code=404, detail='TraitConfigurationTemplates not found')
    return trait_configuration_templates

@router.post('/trait_configuration_templates/', response_model=TraitConfigurationTemplatesResponse)
def create_trait_configuration_templates(item: TraitConfigurationTemplatesCreate, db: Session = Depends(get_db)):
    """Create new trait_configuration_templates"""
    db_trait_configuration_templates = TraitConfigurationTemplates(**item.dict())
    db.add(db_trait_configuration_templates)
    db.commit()
    db.refresh(db_trait_configuration_templates)
    return db_trait_configuration_templates

@router.put('/trait_configuration_templates/{item_id}', response_model=TraitConfigurationTemplatesResponse)
def update_trait_configuration_templates(item_id: UUID, item: TraitConfigurationTemplatesUpdate, db: Session = Depends(get_db)):
    """Update trait_configuration_templates"""
    db_trait_configuration_templates = db.query(TraitConfigurationTemplates).filter(TraitConfigurationTemplates.id == item_id).first()
    if not db_trait_configuration_templates:
        raise HTTPException(status_code=404, detail='TraitConfigurationTemplates not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_trait_configuration_templates, key, value)
    
    db.commit()
    db.refresh(db_trait_configuration_templates)
    return db_trait_configuration_templates

@router.delete('/trait_configuration_templates/{item_id}')
def delete_trait_configuration_templates(item_id: UUID, db: Session = Depends(get_db)):
    """Delete trait_configuration_templates"""
    db_trait_configuration_templates = db.query(TraitConfigurationTemplates).filter(TraitConfigurationTemplates.id == item_id).first()
    if not db_trait_configuration_templates:
        raise HTTPException(status_code=404, detail='TraitConfigurationTemplates not found')
    
    db.delete(db_trait_configuration_templates)
    db.commit()
    return {'message': 'TraitConfigurationTemplates deleted successfully'}

# ============================================================================
# TRAITDEPENDENCIES ENDPOINTS
# ============================================================================

@router.get('/trait_dependencies/', response_model=List[TraitDependenciesResponse])
def get_trait_dependencies(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all trait_dependencies records"""
    trait_dependencies = db.query(TraitDependencies).offset(skip).limit(limit).all()
    return trait_dependencies

@router.get('/trait_dependencies/{item_id}', response_model=TraitDependenciesResponse)
def get_trait_dependencies_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get trait_dependencies by ID"""
    trait_dependencies = db.query(TraitDependencies).filter(TraitDependencies.id == item_id).first()
    if not trait_dependencies:
        raise HTTPException(status_code=404, detail='TraitDependencies not found')
    return trait_dependencies

@router.post('/trait_dependencies/', response_model=TraitDependenciesResponse)
def create_trait_dependencies(item: TraitDependenciesCreate, db: Session = Depends(get_db)):
    """Create new trait_dependencies"""
    db_trait_dependencies = TraitDependencies(**item.dict())
    db.add(db_trait_dependencies)
    db.commit()
    db.refresh(db_trait_dependencies)
    return db_trait_dependencies

@router.put('/trait_dependencies/{item_id}', response_model=TraitDependenciesResponse)
def update_trait_dependencies(item_id: UUID, item: TraitDependenciesUpdate, db: Session = Depends(get_db)):
    """Update trait_dependencies"""
    db_trait_dependencies = db.query(TraitDependencies).filter(TraitDependencies.id == item_id).first()
    if not db_trait_dependencies:
        raise HTTPException(status_code=404, detail='TraitDependencies not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_trait_dependencies, key, value)
    
    db.commit()
    db.refresh(db_trait_dependencies)
    return db_trait_dependencies

@router.delete('/trait_dependencies/{item_id}')
def delete_trait_dependencies(item_id: UUID, db: Session = Depends(get_db)):
    """Delete trait_dependencies"""
    db_trait_dependencies = db.query(TraitDependencies).filter(TraitDependencies.id == item_id).first()
    if not db_trait_dependencies:
        raise HTTPException(status_code=404, detail='TraitDependencies not found')
    
    db.delete(db_trait_dependencies)
    db.commit()
    return {'message': 'TraitDependencies deleted successfully'}

# ============================================================================
# TRAITVERSIONS ENDPOINTS
# ============================================================================

@router.get('/trait_versions/', response_model=List[TraitVersionsResponse])
def get_trait_versions(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all trait_versions records"""
    trait_versions = db.query(TraitVersions).offset(skip).limit(limit).all()
    return trait_versions

@router.get('/trait_versions/{item_id}', response_model=TraitVersionsResponse)
def get_trait_versions_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get trait_versions by ID"""
    trait_versions = db.query(TraitVersions).filter(TraitVersions.id == item_id).first()
    if not trait_versions:
        raise HTTPException(status_code=404, detail='TraitVersions not found')
    return trait_versions

@router.post('/trait_versions/', response_model=TraitVersionsResponse)
def create_trait_versions(item: TraitVersionsCreate, db: Session = Depends(get_db)):
    """Create new trait_versions"""
    db_trait_versions = TraitVersions(**item.dict())
    db.add(db_trait_versions)
    db.commit()
    db.refresh(db_trait_versions)
    return db_trait_versions

@router.put('/trait_versions/{item_id}', response_model=TraitVersionsResponse)
def update_trait_versions(item_id: UUID, item: TraitVersionsUpdate, db: Session = Depends(get_db)):
    """Update trait_versions"""
    db_trait_versions = db.query(TraitVersions).filter(TraitVersions.id == item_id).first()
    if not db_trait_versions:
        raise HTTPException(status_code=404, detail='TraitVersions not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_trait_versions, key, value)
    
    db.commit()
    db.refresh(db_trait_versions)
    return db_trait_versions

@router.delete('/trait_versions/{item_id}')
def delete_trait_versions(item_id: UUID, db: Session = Depends(get_db)):
    """Delete trait_versions"""
    db_trait_versions = db.query(TraitVersions).filter(TraitVersions.id == item_id).first()
    if not db_trait_versions:
        raise HTTPException(status_code=404, detail='TraitVersions not found')
    
    db.delete(db_trait_versions)
    db.commit()
    return {'message': 'TraitVersions deleted successfully'}

# ============================================================================
# TRAITS ENDPOINTS
# ============================================================================

@router.get('/traits/', response_model=List[TraitsResponse])
def get_traits(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all traits records"""
    traits = db.query(Traits).offset(skip).limit(limit).all()
    return traits

@router.get('/traits/{item_id}', response_model=TraitsResponse)
def get_traits_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get traits by ID"""
    traits = db.query(Traits).filter(Traits.id == item_id).first()
    if not traits:
        raise HTTPException(status_code=404, detail='Traits not found')
    return traits

@router.post('/traits/', response_model=TraitsResponse)
def create_traits(item: TraitsCreate, db: Session = Depends(get_db)):
    """Create new traits"""
    db_traits = Traits(**item.dict())
    db.add(db_traits)
    db.commit()
    db.refresh(db_traits)
    return db_traits

@router.put('/traits/{item_id}', response_model=TraitsResponse)
def update_traits(item_id: UUID, item: TraitsUpdate, db: Session = Depends(get_db)):
    """Update traits"""
    db_traits = db.query(Traits).filter(Traits.id == item_id).first()
    if not db_traits:
        raise HTTPException(status_code=404, detail='Traits not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_traits, key, value)
    
    db.commit()
    db.refresh(db_traits)
    return db_traits

@router.delete('/traits/{item_id}')
def delete_traits(item_id: UUID, db: Session = Depends(get_db)):
    """Delete traits"""
    db_traits = db.query(Traits).filter(Traits.id == item_id).first()
    if not db_traits:
        raise HTTPException(status_code=404, detail='Traits not found')
    
    db.delete(db_traits)
    db.commit()
    return {'message': 'Traits deleted successfully'}

# ============================================================================
# USERREGISTRY ENDPOINTS
# ============================================================================

@router.get('/user_registry/', response_model=List[UserRegistryResponse])
def get_user_registry(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    """Get all user_registry records"""
    user_registry = db.query(UserRegistry).offset(skip).limit(limit).all()
    return user_registry

@router.get('/user_registry/{item_id}', response_model=UserRegistryResponse)
def get_user_registry_by_id(item_id: UUID, db: Session = Depends(get_db)):
    """Get user_registry by ID"""
    user_registry = db.query(UserRegistry).filter(UserRegistry.id == item_id).first()
    if not user_registry:
        raise HTTPException(status_code=404, detail='UserRegistry not found')
    return user_registry

@router.post('/user_registry/', response_model=UserRegistryResponse)
def create_user_registry(item: UserRegistryCreate, db: Session = Depends(get_db)):
    """Create new user_registry"""
    db_user_registry = UserRegistry(**item.dict())
    db.add(db_user_registry)
    db.commit()
    db.refresh(db_user_registry)
    return db_user_registry

@router.put('/user_registry/{item_id}', response_model=UserRegistryResponse)
def update_user_registry(item_id: UUID, item: UserRegistryUpdate, db: Session = Depends(get_db)):
    """Update user_registry"""
    db_user_registry = db.query(UserRegistry).filter(UserRegistry.id == item_id).first()
    if not db_user_registry:
        raise HTTPException(status_code=404, detail='UserRegistry not found')
    
    for key, value in item.dict(exclude_unset=True).items():
        setattr(db_user_registry, key, value)
    
    db.commit()
    db.refresh(db_user_registry)
    return db_user_registry

@router.delete('/user_registry/{item_id}')
def delete_user_registry(item_id: UUID, db: Session = Depends(get_db)):
    """Delete user_registry"""
    db_user_registry = db.query(UserRegistry).filter(UserRegistry.id == item_id).first()
    if not db_user_registry:
        raise HTTPException(status_code=404, detail='UserRegistry not found')
    
    db.delete(db_user_registry)
    db.commit()
    return {'message': 'UserRegistry deleted successfully'}
