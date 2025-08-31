-- =============================================
-- Database Initialization Completion
-- =============================================
-- This script provides a summary of the database setup
-- =============================================

DO $$
DECLARE
    platform_table_count INTEGER;
    tenant_table_count INTEGER;
    total_table_count INTEGER;
BEGIN
    -- Count tables in platform_core schema
    SELECT COUNT(*) INTO platform_table_count
    FROM information_schema.tables 
    WHERE table_schema = 'platform_core';
    
    -- Count tables in tenant_acmecorp schema
    SELECT COUNT(*) INTO tenant_table_count
    FROM information_schema.tables 
    WHERE table_schema = 'tenant_acmecorp';
    
    total_table_count := platform_table_count + tenant_table_count;
    
    RAISE NOTICE '=========================================';
    RAISE NOTICE 'NeoSapients Database Setup Complete';
    RAISE NOTICE '=========================================';
    RAISE NOTICE 'Platform Core Tables: %', platform_table_count;
    RAISE NOTICE 'Tenant AcmeCorp Tables: %', tenant_table_count;
    RAISE NOTICE 'Total Tables: %', total_table_count;
    RAISE NOTICE '=========================================';
    RAISE NOTICE 'Database is ready for application deployment!';
    RAISE NOTICE '=========================================';
END $$;
