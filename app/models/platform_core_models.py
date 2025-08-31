"""SQLAlchemy ORM models for platform_core tables"""

from sqlalchemy import Column, String, Text, Boolean, Integer, Numeric, DateTime, JSON, UUID, BigInteger, SmallInteger, Float, Date, Time, CHAR
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class AgentConfigurationStrategyOverrides(Base):
    """SQLAlchemy model for platform_core.agent_configuration_strategy_overrides"""
    __tablename__ = "agent_configuration_strategy_overrides"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    agent_id = Column(UUID, nullable=False, comment='uuid')
    tenant_id = Column(UUID, nullable=False, comment='uuid')
    strategy_key = Column(String(255), nullable=False, comment='character varying')
    strategy_value = Column(JSON, nullable=False, comment='jsonb')
    override_reason = Column(Text, nullable=True, comment='text')
    approved_by = Column(UUID, nullable=True, comment='uuid')
    expires_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # agent_id -> platform_core.agents
    # tenant_id -> platform_core.tenants
    # approved_by -> platform_core.employees
    # created_by -> platform_core.employees

class AgentMarketplace(Base):
    """SQLAlchemy model for platform_core.agent_marketplace"""
    __tablename__ = "agent_marketplace"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    agent_id = Column(UUID, nullable=False, comment='uuid')
    listing_title = Column(String(255), nullable=False, comment='character varying')
    short_description = Column(String(500), nullable=True, comment='character varying')
    long_description = Column(Text, nullable=True, comment='text')
    listing_status = Column(String(50), nullable=True, default='active', comment='character varying')
    is_featured = Column(Boolean, nullable=True, default=False, comment='boolean')
    is_recommended = Column(Boolean, nullable=True, default=False, comment='boolean')
    target_industries = Column(JSON, nullable=True, comment='jsonb')
    target_company_sizes = Column(JSON, nullable=True, comment='jsonb')
    minimum_tier = Column(String(50), nullable=True, comment='character varying')
    screenshots = Column(JSON, nullable=True, comment='jsonb')
    demo_video_url = Column(Text, nullable=True, comment='text')
    documentation_url = Column(Text, nullable=True, comment='text')
    support_url = Column(Text, nullable=True, comment='text')
    pricing_tier = Column(String(50), nullable=True, comment='character varying')
    base_monthly_price = Column(Numeric(10, 2), nullable=True, comment='numeric')
    usage_based_pricing = Column(JSON, nullable=True, comment='jsonb')
    trial_period_days = Column(Integer, nullable=True, default=14, comment='integer')
    estimated_setup_time = Column(Integer, nullable=True, comment='integer')
    resource_requirements = Column(JSON, nullable=True, comment='jsonb')
    integration_requirements = Column(JSON, nullable=True, comment='jsonb')
    tags = Column(JSON, nullable=True, comment='jsonb')
    keywords = Column(JSON, nullable=True, comment='jsonb')
    category_path = Column(String(255), nullable=True, comment='character varying')
    view_count = Column(Integer, nullable=True, default=0, comment='integer')
    trial_count = Column(Integer, nullable=True, default=0, comment='integer')
    subscription_count = Column(Integer, nullable=True, default=0, comment='integer')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    published_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    updated_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # agent_id -> platform_core.agents
    # created_by -> platform_core.employees
    # updated_by -> platform_core.employees

class AgentPricing(Base):
    """SQLAlchemy model for platform_core.agent_pricing"""
    __tablename__ = "agent_pricing"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    agent_id = Column(UUID, nullable=False, comment='uuid')
    pricing_model_name = Column(String(100), nullable=False, comment='character varying')
    pricing_type = Column(String(50), nullable=False, comment='character varying')
    base_price = Column(Numeric(10, 2), nullable=True, comment='numeric')
    currency = Column(CHAR(3), nullable=True, default='USD', comment='char(3)')
    billing_frequency = Column(String(50), nullable=True, default='monthly', comment='character varying')
    usage_unit = Column(String(50), nullable=True, comment='character varying')
    price_per_unit = Column(Numeric(8, 4), nullable=True, comment='numeric')
    included_units = Column(Integer, nullable=True, comment='integer')
    overage_price = Column(Numeric(8, 4), nullable=True, comment='numeric')
    tier_name = Column(String(50), nullable=True, comment='character varying')
    user_limit = Column(Integer, nullable=True, comment='integer')
    deployment_limit = Column(Integer, nullable=True, comment='integer')
    feature_limits = Column(JSON, nullable=True, comment='jsonb')
    volume_discounts = Column(JSON, nullable=True, comment='jsonb')
    promotional_price = Column(Numeric(10, 2), nullable=True, comment='numeric')
    promotion_end_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    trial_period_days = Column(Integer, nullable=True, default=14, comment='integer')
    setup_fee = Column(Numeric(10, 2), nullable=True, comment='numeric')
    cancellation_fee = Column(Numeric(10, 2), nullable=True, comment='numeric')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    effective_date = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    end_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # agent_id -> platform_core.agents
    # created_by -> platform_core.employees

class AgentTemplates(Base):
    """SQLAlchemy model for platform_core.agent_templates"""
    __tablename__ = "agent_templates"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    name = Column(String(255), nullable=False, comment='character varying')
    slug = Column(String(100), nullable=False, comment='character varying')
    description = Column(Text, nullable=True, comment='text')
    category = Column(String(100), nullable=True, comment='character varying')
    industry = Column(String(100), nullable=True, comment='character varying')
    use_case = Column(String(255), nullable=True, comment='character varying')
    complexity_level = Column(String(50), nullable=True, comment='character varying')
    template_config = Column(JSON, nullable=True, comment='jsonb')
    default_traits = Column(JSON, nullable=True, comment='jsonb')
    required_traits = Column(JSON, nullable=True, comment='jsonb')
    optional_traits = Column(JSON, nullable=True, comment='jsonb')
    configurable_params = Column(JSON, nullable=True, comment='jsonb')
    version = Column(String(20), nullable=True, default='1.0.0', comment='character varying')
    is_public = Column(Boolean, nullable=True, default=True, comment='boolean')
    target_tenant_types = Column(JSON, nullable=True, comment='jsonb')
    usage_count = Column(Integer, nullable=True, default=0, comment='integer')
    average_rating = Column(Numeric(3, 2), nullable=True, comment='numeric')
    performance_benchmark = Column(JSON, nullable=True, comment='jsonb')
    estimated_cost = Column(Numeric(8, 2), nullable=True, comment='numeric')
    documentation = Column(Text, nullable=True, comment='text')
    setup_instructions = Column(Text, nullable=True, comment='text')
    use_case_examples = Column(JSON, nullable=True, comment='jsonb')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    updated_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # created_by -> platform_core.employees
    # updated_by -> platform_core.employees

class AgentTraits(Base):
    """SQLAlchemy model for platform_core.agent_traits"""
    __tablename__ = "agent_traits"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    agent_version_id = Column(UUID, nullable=False, comment='uuid')
    trait_id = Column(String(255), nullable=False, comment='character varying')
    trait_version = Column(String(20), nullable=True, comment='character varying')
    trait_name = Column(String(255), nullable=True, comment='character varying')
    trait_category = Column(String(100), nullable=True, comment='character varying')
    configuration = Column(JSON, nullable=True, comment='jsonb')
    is_required = Column(Boolean, nullable=True, default=False, comment='boolean')
    execution_priority = Column(Integer, nullable=True, default=50, comment='integer')
    config_source = Column(String(50), nullable=True, default='platform', comment='character varying')
    overrides = Column(JSON, nullable=True, comment='jsonb')
    performance_impact = Column(String(50), nullable=True, comment='character varying')
    resource_cost = Column(Numeric(5, 2), nullable=True, default=1.0, comment='numeric')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # agent_version_id -> platform_core.agent_versions
    # created_by -> platform_core.employees

class AgentVersions(Base):
    """SQLAlchemy model for platform_core.agent_versions"""
    __tablename__ = "agent_versions"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    agent_id = Column(UUID, nullable=False, comment='uuid')
    version = Column(String(20), nullable=False, comment='character varying')
    version_name = Column(String(255), nullable=True, comment='character varying')
    description = Column(Text, nullable=True, comment='text')
    changelog = Column(Text, nullable=True, comment='text')
    version_type = Column(String(50), nullable=True, comment='character varying')
    status = Column(String(50), nullable=True, default='active', comment='character varying')
    is_current = Column(Boolean, nullable=True, default=False, comment='boolean')
    agent_configuration = Column(JSON, nullable=True, comment='jsonb')
    trait_composition = Column(JSON, nullable=True, comment='jsonb')
    template_overrides = Column(JSON, nullable=True, comment='jsonb')
    inherited_config = Column(JSON, nullable=True, comment='jsonb')
    performance_metrics = Column(JSON, nullable=True, comment='jsonb')
    quality_score = Column(Numeric(3, 2), nullable=True, comment='numeric')
    test_results = Column(JSON, nullable=True, comment='jsonb')
    security_scan = Column(JSON, nullable=True, comment='jsonb')
    deployment_ready = Column(Boolean, nullable=True, default=False, comment='boolean')
    deployment_config = Column(JSON, nullable=True, comment='jsonb')
    resource_requirements = Column(JSON, nullable=True, comment='jsonb')
    parent_version_id = Column(UUID, nullable=True, comment='uuid')
    branched_from_id = Column(UUID, nullable=True, comment='uuid')
    release_notes = Column(Text, nullable=True, comment='text')
    release_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    end_of_life_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    approval_status = Column(String(50), nullable=True, default='pending', comment='character varying')
    security_scan_status = Column(String(50), nullable=True, default='pending', comment='character varying')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    updated_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # agent_id -> platform_core.agents
    # parent_version_id -> platform_core.agent_versions
    # branched_from_id -> platform_core.agent_versions
    # created_by -> platform_core.employees
    # updated_by -> platform_core.employees

class Agents(Base):
    """SQLAlchemy model for platform_core.agents"""
    __tablename__ = "agents"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    name = Column(String(255), nullable=False, comment='character varying')
    slug = Column(String(100), nullable=False, comment='character varying')
    description = Column(Text, nullable=True, comment='text')
    agent_type = Column(String(50), nullable=True, default='standard', comment='character varying')
    is_custom_agent = Column(Boolean, nullable=True, default=False, comment='boolean')
    custom_for_tenant = Column(UUID, nullable=True, comment='uuid')
    category = Column(String(100), nullable=True, comment='character varying')
    industry = Column(String(100), nullable=True, comment='character varying')
    use_case = Column(String(255), nullable=True, comment='character varying')
    source_template_id = Column(UUID, nullable=True, comment='uuid')
    template_version = Column(String(20), nullable=True, comment='character varying')
    is_template_derived = Column(Boolean, nullable=True, default=False, comment='boolean')
    status = Column(String(50), nullable=True, default='active', comment='character varying')
    visibility = Column(String(50), nullable=True, default='public', comment='character varying')
    current_version_id = Column(UUID, nullable=True, comment='uuid')
    latest_version = Column(String(20), nullable=True, comment='character varying')
    is_marketplace_ready = Column(Boolean, nullable=True, default=False, comment='boolean')
    pricing_model = Column(String(50), nullable=True, comment='character varying')
    base_price = Column(Numeric(10, 2), nullable=True, comment='numeric')
    average_rating = Column(Numeric(3, 2), nullable=True, comment='numeric')
    total_deployments = Column(Integer, nullable=True, default=0, comment='integer')
    performance_score = Column(Numeric(3, 2), nullable=True, comment='numeric')
    tags = Column(JSON, nullable=True, comment='jsonb')
    agent_metadata = Column("metadata", JSON, nullable=True, comment='jsonb')
    approval_status = Column(String(50), nullable=True, default='pending', comment='character varying')
    compliance_requirements = Column(JSON, nullable=True, comment='jsonb')
    security_classification = Column(String(50), nullable=True, default='internal', comment='character varying')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    updated_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # custom_for_tenant -> platform_core.tenants
    # created_by -> platform_core.employees
    # updated_by -> platform_core.employees

class CustomerConfigurationOverrides(Base):
    """SQLAlchemy model for platform_core.customer_configuration_overrides"""
    __tablename__ = "customer_configuration_overrides"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    tenant_id = Column(UUID, nullable=False, comment='uuid')
    config_key = Column(String(255), nullable=False, comment='character varying')
    config_value = Column(JSON, nullable=False, comment='jsonb')
    override_reason = Column(Text, nullable=True, comment='text')
    approved_by = Column(UUID, nullable=True, comment='uuid')
    expires_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # tenant_id -> platform_core.tenants
    # approved_by -> platform_core.employees
    # created_by -> platform_core.employees

class DeploymentApprovals(Base):
    """SQLAlchemy model for platform_core.deployment_approvals"""
    __tablename__ = "deployment_approvals"
    __table_args__ = {"schema": "platform_core"}

    approval_id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    deployment_id = Column(UUID, nullable=False, comment='uuid')
    required_approver_role = Column(String(100), nullable=True, comment='character varying')
    approver_id = Column(UUID, nullable=True, comment='uuid')
    approval_status = Column(String(20), nullable=True, default='pending', comment='character varying')
    approval_notes = Column(Text, nullable=True, comment='text')
    approved_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    business_justification = Column(Text, nullable=True, comment='text')
    risk_level = Column(String(20), nullable=True, comment='character varying')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    expires_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')

    # Relationships
    # deployment_id -> platform_core.deployment_history
    # approver_id -> platform_core.employees

class DeploymentHistory(Base):
    """SQLAlchemy model for platform_core.deployment_history"""
    __tablename__ = "deployment_history"
    __table_args__ = {"schema": "platform_core"}

    deployment_id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    pipeline_id = Column(UUID, nullable=True, comment='uuid')
    target_type = Column(String(20), nullable=False, comment='character varying')
    target_id = Column(UUID, nullable=False, comment='uuid')
    target_version = Column(String(50), nullable=True, comment='character varying')
    target_name = Column(String(200), nullable=True, comment='character varying')
    environment_id = Column(UUID, nullable=True, comment='uuid')
    tenant_id = Column(UUID, nullable=True, comment='uuid')
    deployment_status = Column(String(20), nullable=True, default='pending', comment='character varying')
    started_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    completed_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    started_by = Column(UUID, nullable=True, comment='uuid')
    deployment_config = Column(JSON, nullable=True, comment='jsonb')
    deployment_logs = Column(Text, nullable=True, comment='text')
    error_details = Column(Text, nullable=True, comment='text')
    success_details = Column(Text, nullable=True, comment='text')
    is_rollback = Column(Boolean, nullable=True, default=False, comment='boolean')
    rolled_back_from = Column(UUID, nullable=True, comment='uuid')
    rollback_reason = Column(Text, nullable=True, comment='text')
    deployment_duration_ms = Column(Integer, nullable=True, comment='integer')
    health_check_passed = Column(Boolean, nullable=True, default=False, comment='boolean')
    approval_status = Column(String(50), nullable=True, default='pending', comment='character varying')
    security_scan_status = Column(String(50), nullable=True, default='pending', comment='character varying')

    # Relationships
    # pipeline_id -> platform_core.deployment_pipelines
    # environment_id -> platform_core.environments
    # tenant_id -> platform_core.tenants
    # started_by -> platform_core.employees
    # rolled_back_from -> platform_core.deployment_history

class DeploymentPipelines(Base):
    """SQLAlchemy model for platform_core.deployment_pipelines"""
    __tablename__ = "deployment_pipelines"
    __table_args__ = {"schema": "platform_core"}

    pipeline_id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    pipeline_name = Column(String(200), nullable=False, comment='character varying')
    tenant_id = Column(UUID, nullable=True, comment='uuid')
    source_environment_id = Column(UUID, nullable=True, comment='uuid')
    target_environment_id = Column(UUID, nullable=True, comment='uuid')
    approval_required = Column(Boolean, nullable=True, default=False, comment='boolean')
    testing_required = Column(Boolean, nullable=True, default=True, comment='boolean')
    minimum_test_coverage = Column(Numeric(3, 2), nullable=True, comment='numeric')
    performance_threshold = Column(JSON, nullable=True, comment='jsonb')
    status = Column(String(20), nullable=True, default='active', comment='character varying')
    is_default = Column(Boolean, nullable=True, default=False, comment='boolean')
    description = Column(Text, nullable=True, comment='text')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    last_updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # tenant_id -> platform_core.tenants
    # source_environment_id -> platform_core.environments
    # target_environment_id -> platform_core.environments
    # created_by -> platform_core.employees

class DynamicConfigurationValues(Base):
    """SQLAlchemy model for platform_core.dynamic_configuration_values"""
    __tablename__ = "dynamic_configuration_values"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    config_key = Column(String(255), nullable=False, comment='character varying')
    config_value = Column(JSON, nullable=False, comment='jsonb')
    config_type = Column(String(50), nullable=False, comment='character varying')
    tenant_id = Column(UUID, nullable=True, comment='uuid')
    environment = Column(String(50), nullable=True, default='production', comment='character varying')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # tenant_id -> platform_core.tenants
    # created_by -> platform_core.employees

class EmployeePermissionOverrides(Base):
    """SQLAlchemy model for platform_core.employee_permission_overrides"""
    __tablename__ = "employee_permission_overrides"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    employee_id = Column(UUID, nullable=False, comment='uuid')
    permission_id = Column(UUID, nullable=False, comment='uuid')
    override_type = Column(String(20), nullable=False, comment='character varying')
    reason = Column(Text, nullable=True, comment='text')
    created_by = Column(UUID, nullable=True, comment='uuid')
    expires_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # employee_id -> platform_core.employees
    # permission_id -> platform_core.permissions
    # created_by -> platform_core.employees

class EmployeeRole(Base):
    """SQLAlchemy model for platform_core.employee_roles"""
    __tablename__ = "employee_roles"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    employee_id = Column(UUID, nullable=False, comment='uuid')
    role_id = Column(UUID, nullable=False, comment='uuid')
    assigned_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')
    assigned_by = Column(UUID, nullable=True, comment='uuid')
    expires_at = Column(DateTime, nullable=True, comment='timestamp without time zone')

    # Relationships
    # employee_id -> platform_core.employees
    # role_id -> platform_core.roles
    # assigned_by -> platform_core.employees

class Employees(Base):
    """SQLAlchemy model for platform_core.employees"""
    __tablename__ = "employees"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    employee_id = Column(String(50), nullable=True, comment='character varying')
    email = Column(String(255), nullable=False, comment='character varying')
    username = Column(String(100), nullable=True, comment='character varying')
    first_name = Column(String(100), nullable=False, comment='character varying')
    last_name = Column(String(100), nullable=False, comment='character varying')
    display_name = Column(String(255), nullable=True, comment='character varying')
    avatar_url = Column(Text, nullable=True, comment='text')
    department = Column(String(100), nullable=True, comment='character varying')
    job_title = Column(String(100), nullable=True, comment='character varying')
    manager_id = Column(UUID, nullable=True, comment='uuid')
    office_location = Column(String(100), nullable=True, comment='character varying')
    access_level = Column(String(50), nullable=False, default='basic', comment='character varying')
    password_hash = Column(Text, nullable=True, comment='text')
    must_change_password = Column(Boolean, nullable=True, default=True, comment='boolean')
    password_changed_at = Column(DateTime, nullable=True, comment='timestamp without time zone')
    last_login_at = Column(DateTime, nullable=True, comment='timestamp without time zone')
    mfa_enabled = Column(Boolean, nullable=True, default=True, comment='boolean')
    mfa_secret = Column(Text, nullable=True, comment='text')
    backup_codes = Column(JSON, nullable=True, comment='jsonb')
    sso_provider = Column(String(50), nullable=True, comment='character varying')
    sso_user_id = Column(String(255), nullable=True, comment='character varying')
    status = Column(String(50), nullable=False, default='active', comment='character varying')
    employment_type = Column(String(50), nullable=True, comment='character varying')
    start_date = Column(Date, nullable=True, comment='date')
    end_date = Column(Date, nullable=True, comment='date')
    tenant_access_scope = Column(String(50), nullable=True, default='all', comment='character varying')
    accessible_tenants = Column(JSON, nullable=True, comment='jsonb')
    feature_permissions = Column(JSON, nullable=True, default='{}', comment='jsonb')
    last_password_change = Column(DateTime, nullable=True, comment='timestamp without time zone')
    failed_login_attempts = Column(Integer, nullable=True, default=0, comment='integer')
    locked_until = Column(DateTime, nullable=True, comment='timestamp without time zone')
    created_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')
    updated_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    updated_by = Column(UUID, nullable=True, comment='uuid')

class EnvironmentConfigurationValues(Base):
    """SQLAlchemy model for platform_core.environment_configuration_values"""
    __tablename__ = "environment_configuration_values"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    config_key = Column(String(255), nullable=False, comment='character varying')
    config_value = Column(JSON, nullable=False, comment='jsonb')
    environment = Column(String(50), nullable=False, comment='character varying')
    tenant_id = Column(UUID, nullable=True, comment='uuid')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # tenant_id -> platform_core.tenants
    # created_by -> platform_core.employees

class EnvironmentResources(Base):
    """SQLAlchemy model for platform_core.environment_resources"""
    __tablename__ = "environment_resources"
    __table_args__ = {"schema": "platform_core"}

    resource_id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    environment_id = Column(UUID, nullable=False, comment='uuid')
    tenant_id = Column(UUID, nullable=True, comment='uuid')
    allocated_cpu_cores = Column(Numeric(4, 2), nullable=True, comment='numeric')
    allocated_memory_gb = Column(Numeric(6, 2), nullable=True, comment='numeric')
    allocated_storage_gb = Column(Integer, nullable=True, comment='integer')
    current_cpu_usage = Column(Numeric(4, 2), nullable=True, comment='numeric')
    current_memory_usage = Column(Numeric(6, 2), nullable=True, comment='numeric')
    current_storage_usage = Column(Integer, nullable=True, comment='integer')
    estimated_monthly_cost = Column(Numeric(10, 2), nullable=True, comment='numeric')
    last_monitored_at = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    resource_status = Column(String(20), nullable=True, default='healthy', comment='character varying')
    resource_quota_config = Column(JSON, nullable=True, comment='jsonb')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # environment_id -> platform_core.environments
    # tenant_id -> platform_core.tenants

class Environments(Base):
    """SQLAlchemy model for platform_core.environments"""
    __tablename__ = "environments"
    __table_args__ = {"schema": "platform_core"}

    environment_id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    environment_name = Column(String(100), nullable=False, comment='character varying')
    environment_type = Column(String(20), nullable=False, comment='character varying')
    isolation_level = Column(String(20), nullable=True, default='shared', comment='character varying')
    cpu_cores = Column(Integer, nullable=True, comment='integer')
    memory_gb = Column(Integer, nullable=True, comment='integer')
    storage_gb = Column(Integer, nullable=True, comment='integer')
    region = Column(String(50), nullable=True, comment='character varying')
    status = Column(String(20), nullable=True, default='active', comment='character varying')
    compliance_level = Column(String(50), nullable=True, comment='character varying')
    audit_enabled = Column(Boolean, nullable=True, default=False, comment='boolean')
    description = Column(Text, nullable=True, comment='text')
    approval_status = Column(String(50), nullable=True, default='pending', comment='character varying')
    compliance_requirements = Column(JSON, nullable=True, comment='jsonb')
    security_classification = Column(String(50), nullable=True, default='confidential', comment='character varying')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    last_updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # created_by -> platform_core.employees

class IntegrationTemplateVersions(Base):
    """SQLAlchemy model for platform_core.integration_template_versions"""
    __tablename__ = "integration_template_versions"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    template_id = Column(UUID, nullable=False, comment='uuid')
    version_number = Column(String(20), nullable=False, comment='character varying')
    version_tag = Column(String(50), nullable=True, comment='character varying')
    is_current_version = Column(Boolean, nullable=True, default=False, comment='boolean')
    git_repository_url = Column(String(500), nullable=True, comment='character varying')
    git_commit_hash = Column(String(40), nullable=True, comment='character varying')
    git_branch = Column(String(100), nullable=True, comment='character varying')
    git_tag = Column(String(100), nullable=True, comment='character varying')
    integration_code_package = Column(JSON, nullable=True, comment='jsonb')
    data_transformation_rules = Column(JSON, nullable=True, comment='jsonb')
    business_process_workflows = Column(JSON, nullable=True, comment='jsonb')
    configuration_strategy = Column(JSON, nullable=True, comment='jsonb')
    default_configuration = Column(JSON, nullable=True, comment='jsonb')
    customizable_settings = Column(String, nullable=True, comment='ARRAY')
    protected_settings = Column(String, nullable=True, comment='ARRAY')
    retry_policy_config = Column(JSON, nullable=True, comment='jsonb')
    circuit_breaker_config = Column(JSON, nullable=True, comment='jsonb')
    fallback_behavior_config = Column(JSON, nullable=True, comment='jsonb')
    mcp_protocol_version = Column(String(10), nullable=True, comment='character varying')
    mcp_required_capabilities = Column(String, nullable=True, comment='ARRAY')
    mcp_tool_configurations = Column(JSON, nullable=True, comment='jsonb')
    mcp_connection_settings = Column(JSON, nullable=True, comment='jsonb')
    changes_from_previous = Column(Text, nullable=True, comment='text')
    breaking_changes = Column(Boolean, nullable=True, default=False, comment='boolean')
    migration_guide = Column(Text, nullable=True, comment='text')
    compatibility_notes = Column(Text, nullable=True, comment='text')
    test_results = Column(JSON, nullable=True, comment='jsonb')
    security_scan_results = Column(JSON, nullable=True, comment='jsonb')
    performance_benchmarks = Column(JSON, nullable=True, comment='jsonb')
    release_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    deprecation_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    end_of_life_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    released_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # template_id -> platform_core.integration_templates
    # released_by -> platform_core.employees

class IntegrationTemplates(Base):
    """SQLAlchemy model for platform_core.integration_templates"""
    __tablename__ = "integration_templates"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    name = Column(String(100), nullable=False, comment='character varying')
    slug = Column(String(100), nullable=False, comment='character varying')
    integration_type_id = Column(UUID, nullable=True, comment='uuid')
    category = Column(String(50), nullable=True, comment='character varying')
    industry_vertical = Column(String(50), nullable=True, comment='character varying')
    complexity_level = Column(String(20), nullable=True, comment='character varying')
    business_processes = Column(String, nullable=True, comment='ARRAY')
    data_transformation_included = Column(Boolean, nullable=True, default=False, comment='boolean')
    workflow_orchestration_included = Column(Boolean, nullable=True, default=False, comment='boolean')
    supported_operations = Column(String, nullable=True, comment='ARRAY')
    api_coverage_level = Column(String(20), nullable=True, comment='character varying')
    description = Column(Text, nullable=True, comment='text')
    use_cases = Column(String, nullable=True, comment='ARRAY')
    prerequisites = Column(String, nullable=True, comment='ARRAY')
    setup_complexity_hours = Column(Integer, nullable=True, comment='integer')
    documentation_url = Column(String(500), nullable=True, comment='character varying')
    setup_guide_url = Column(String(500), nullable=True, comment='character varying')
    api_documentation_url = Column(String(500), nullable=True, comment='character varying')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    is_featured = Column(Boolean, nullable=True, default=False, comment='boolean')
    is_public = Column(Boolean, nullable=True, default=True, comment='boolean')
    total_deployments = Column(Integer, nullable=True, default=0, comment='integer')
    success_rate = Column(Numeric(5, 2), nullable=True, comment='numeric')
    average_setup_time_hours = Column(Numeric(4, 1), nullable=True, comment='numeric')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # integration_type_id -> platform_core.integration_types
    # created_by -> platform_core.employees

class IntegrationTypes(Base):
    """SQLAlchemy model for platform_core.integration_types"""
    __tablename__ = "integration_types"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    type_name = Column(String(50), nullable=False, comment='character varying')
    type_slug = Column(String(50), nullable=False, comment='character varying')
    category = Column(String(30), nullable=True, comment='character varying')
    communication_pattern = Column(String(30), nullable=True, comment='character varying')
    supported_protocols = Column(String, nullable=True, comment='ARRAY')
    default_port = Column(Integer, nullable=True, comment='integer')
    requires_persistent_connection = Column(Boolean, nullable=True, default=False, comment='boolean')
    supports_bidirectional = Column(Boolean, nullable=True, default=False, comment='boolean')
    supported_auth_methods = Column(String, nullable=True, comment='ARRAY')
    requires_credentials = Column(Boolean, nullable=True, default=True, comment='boolean')
    supports_credential_rotation = Column(Boolean, nullable=True, default=False, comment='boolean')
    configuration_schema = Column(JSON, nullable=True, comment='jsonb')
    default_configuration = Column(JSON, nullable=True, comment='jsonb')
    supports_batch_operations = Column(Boolean, nullable=True, default=False, comment='boolean')
    supports_real_time = Column(Boolean, nullable=True, default=False, comment='boolean')
    supports_data_transformation = Column(Boolean, nullable=True, default=False, comment='boolean')
    max_concurrent_connections = Column(Integer, nullable=True, default=10, comment='integer')
    default_retry_policy = Column(JSON, nullable=True, comment='jsonb')
    default_circuit_breaker_config = Column(JSON, nullable=True, comment='jsonb')
    default_timeout_seconds = Column(Integer, nullable=True, default=30, comment='integer')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    is_mcp_based = Column(Boolean, nullable=True, default=False, comment='boolean')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # created_by -> platform_core.employees

class Permissions(Base):
    """SQLAlchemy model for platform_core.permissions"""
    __tablename__ = "permissions"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    permission_name = Column(String(100), nullable=False, comment='character varying')
    permission_category = Column(String(50), nullable=True, comment='character varying')
    description = Column(Text, nullable=True, comment='text')
    is_dangerous = Column(Boolean, nullable=True, default=False, comment='boolean')
    created_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')

class RolePermission(Base):
    """SQLAlchemy model for platform_core.role_permissions"""
    __tablename__ = "role_permissions"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    role_id = Column(UUID, nullable=False, comment='uuid')
    permission_id = Column(UUID, nullable=False, comment='uuid')
    assigned_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')
    assigned_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # role_id -> platform_core.roles
    # permission_id -> platform_core.permissions
    # assigned_by -> platform_core.employees

class Roles(Base):
    """SQLAlchemy model for platform_core.roles"""
    __tablename__ = "roles"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    role_name = Column(String(100), nullable=False, comment='character varying')
    description = Column(Text, nullable=True, comment='text')
    is_system_role = Column(Boolean, nullable=True, default=True, comment='boolean')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    created_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')
    updated_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    updated_by = Column(UUID, nullable=True, comment='uuid')

class SchemaMetadata(Base):
    """SQLAlchemy model for platform_core.schema_metadata"""
    __tablename__ = "schema_metadata"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    file_name = Column(Text, nullable=False, comment='text')
    schema_name = Column(Text, nullable=False, comment='text')
    processed_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    status = Column(Text, nullable=True, default='processed', comment='text')
    table_count = Column(Integer, nullable=True, default=0, comment='integer')

class TenantAgentSubscription(Base):
    """SQLAlchemy model for platform_core.tenant_agent_subscriptions"""
    __tablename__ = "tenant_agent_subscriptions"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    tenant_id = Column(UUID, nullable=False, comment='uuid')
    agent_id = Column(UUID, nullable=False, comment='uuid')
    subscription_type = Column(String(50), nullable=True, default='standard', comment='character varying')
    subscription_status = Column(String(50), nullable=True, default='active', comment='character varying')
    agent_version = Column(String(20), nullable=True, comment='character varying')
    start_date = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    end_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    trial_end_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    auto_renew = Column(Boolean, nullable=True, default=True, comment='boolean')
    monthly_price = Column(Numeric(10, 2), nullable=True, comment='numeric')
    usage_limits = Column(JSON, nullable=True, comment='jsonb')
    billing_cycle = Column(String(50), nullable=True, default='monthly', comment='character varying')
    deployment_approved = Column(Boolean, nullable=True, default=False, comment='boolean')
    max_deployments = Column(Integer, nullable=True, default=1, comment='integer')
    current_deployments = Column(Integer, nullable=True, default=0, comment='integer')
    customization_level = Column(String(50), nullable=True, default='basic', comment='character varying')
    custom_traits_allowed = Column(Boolean, nullable=True, default=False, comment='boolean')
    config_override_allowed = Column(Boolean, nullable=True, default=True, comment='boolean')
    support_level = Column(String(50), nullable=True, default='standard', comment='character varying')
    sla_response_hours = Column(Integer, nullable=True, default=24, comment='integer')
    dedicated_support = Column(Boolean, nullable=True, default=False, comment='boolean')
    total_usage_hours = Column(Numeric(10, 2), nullable=True, default=0, comment='numeric')
    last_deployment = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    usage_statistics = Column(JSON, nullable=True, comment='jsonb')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    updated_by = Column(UUID, nullable=True, comment='uuid')

    # Relationships
    # agent_id -> platform_core.agents
    # created_by -> platform_core.employees
    # updated_by -> platform_core.employees
    # tenant_id -> platform_core.tenants

class Tenants(Base):
    """SQLAlchemy model for platform_core.tenants"""
    __tablename__ = "tenants"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    slug = Column(String(50), nullable=False, comment='character varying')
    schema_name = Column(String(63), nullable=False, comment='character varying')
    name = Column(String(255), nullable=False, comment='character varying')
    display_name = Column(String(255), nullable=True, comment='character varying')
    description = Column(Text, nullable=True, comment='text')
    tenant_type = Column(String(50), nullable=False, comment='character varying')
    industry = Column(String(100), nullable=True, comment='character varying')
    industry_vertical = Column(String(100), nullable=True, comment='character varying')
    company_size = Column(String(50), nullable=True, comment='character varying')
    status = Column(String(50), nullable=False, default='active', comment='character varying')
    subscription_tier = Column(String(50), nullable=False, default='basic', comment='character varying')
    country_code = Column(String(2), nullable=True, comment='character(2)')
    data_residency = Column(String(50), nullable=True, comment='character varying')
    compliance_level = Column(String(50), nullable=True, default='basic', comment='character varying')
    max_users = Column(Integer, nullable=True, default=10, comment='integer')
    max_agents = Column(Integer, nullable=True, default=100, comment='integer')
    max_storage_gb = Column(Integer, nullable=True, default=10, comment='integer')
    schema_created_at = Column(DateTime, nullable=True, comment='timestamp without time zone')
    schema_version = Column(String(20), nullable=True, default='1.0.0', comment='character varying')
    backup_enabled = Column(Boolean, nullable=True, default=True, comment='boolean')
    created_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')
    updated_at = Column(DateTime, nullable=True, default=func.now(), comment='timestamp without time zone')
    created_by = Column(UUID, nullable=True, comment='uuid')
    updated_by = Column(UUID, nullable=True, comment='uuid')

class TraitConfigurationTemplates(Base):
    """SQLAlchemy model for platform_core.trait_configuration_templates"""
    __tablename__ = "trait_configuration_templates"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    trait_id = Column(UUID, nullable=False, comment='uuid')
    template_name = Column(String(100), nullable=False, comment='character varying')
    configuration_data = Column(JSON, nullable=False, comment='jsonb')
    description = Column(Text, nullable=True, comment='text')
    usage_instructions = Column(Text, nullable=True, comment='text')
    is_default = Column(Boolean, nullable=True, default=False, comment='boolean')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # trait_id -> platform_core.traits
    # created_by -> platform_core.employees

class TraitDependencies(Base):
    """SQLAlchemy model for platform_core.trait_dependencies"""
    __tablename__ = "trait_dependencies"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    source_trait_id = Column(UUID, nullable=False, comment='uuid')
    target_trait_id = Column(UUID, nullable=False, comment='uuid')
    dependency_type = Column(String(30), nullable=False, comment='character varying')
    relationship_strength = Column(String(20), nullable=True, default='required', comment='character varying')
    source_min_version = Column(String(20), nullable=True, comment='character varying')
    source_max_version = Column(String(20), nullable=True, comment='character varying')
    target_min_version = Column(String(20), nullable=True, comment='character varying')
    target_max_version = Column(String(20), nullable=True, comment='character varying')
    validation_error_message = Column(Text, nullable=True, comment='text')
    description = Column(Text, nullable=True, comment='text')
    rationale = Column(Text, nullable=True, comment='text')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    is_enforced = Column(Boolean, nullable=True, default=True, comment='boolean')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # source_trait_id -> platform_core.traits
    # target_trait_id -> platform_core.traits
    # created_by -> platform_core.employees

class TraitVersions(Base):
    """SQLAlchemy model for platform_core.trait_versions"""
    __tablename__ = "trait_versions"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    trait_id = Column(UUID, nullable=False, comment='uuid')
    version_number = Column(String(20), nullable=False, comment='character varying')
    version_tag = Column(String(50), nullable=True, comment='character varying')
    is_current_version = Column(Boolean, nullable=True, default=False, comment='boolean')
    implementation_package_url = Column(String(500), nullable=True, comment='character varying')
    implementation_checksum = Column(String(128), nullable=True, comment='character varying')
    configuration_schema = Column(JSON, nullable=True, comment='jsonb')
    breaking_changes_from_previous = Column(Boolean, nullable=True, default=False, comment='boolean')
    release_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    deprecation_date = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    released_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # trait_id -> platform_core.traits
    # released_by -> platform_core.employees

class Traits(Base):
    """SQLAlchemy model for platform_core.traits"""
    __tablename__ = "traits"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    name = Column(String(100), nullable=False, comment='character varying')
    slug = Column(String(100), nullable=False, comment='character varying')
    category = Column(String(50), nullable=True, comment='character varying')
    trait_type = Column(String(30), nullable=True, default='behavioral', comment='character varying')
    implementation_methods = Column(String, nullable=True, comment='ARRAY')
    target_layer = Column(String(20), nullable=True, comment='character varying')
    has_configuration = Column(Boolean, nullable=True, default=False, comment='boolean')
    configuration_schema = Column(JSON, nullable=True, comment='jsonb')
    default_configuration = Column(JSON, nullable=True, comment='jsonb')
    description = Column(Text, nullable=True, comment='text')
    documentation_url = Column(String(500), nullable=True, comment='character varying')
    is_active = Column(Boolean, nullable=True, default=True, comment='boolean')
    created_by = Column(UUID, nullable=True, comment='uuid')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')

    # Relationships
    # created_by -> platform_core.employees

class UserRegistry(Base):
    """SQLAlchemy model for platform_core.user_registry"""
    __tablename__ = "user_registry"
    __table_args__ = {"schema": "platform_core"}

    id = Column(UUID, nullable=False, primary_key=True, default=func.gen_random_uuid(), comment='uuid')
    email = Column(String(255), nullable=False, comment='character varying')
    first_name = Column(String(100), nullable=True, comment='character varying')
    last_name = Column(String(100), nullable=True, comment='character varying')
    status = Column(String(50), nullable=True, default='active', comment='character varying')
    last_login = Column(DateTime(timezone=True), nullable=True, comment='timestamp with time zone')
    created_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
    updated_at = Column(DateTime(timezone=True), nullable=True, default=func.now(), comment='timestamp with time zone')
