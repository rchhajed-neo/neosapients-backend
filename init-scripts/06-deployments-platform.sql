-- =============================================
-- Deployments Platform Tables Initialization
-- =============================================
-- This script checks for all deployments platform tables and creates missing ones
-- =============================================

DO $$
DECLARE
    expected_tables TEXT[] := ARRAY[
        'environments',
        'deployment_pipelines',
        'deployment_history',
        'environment_resources',
        'deployment_approvals'
    ];
    missing_tables TEXT[] := ARRAY[]::TEXT[];
    expected_table TEXT;
    table_exists BOOLEAN;
    sql_content TEXT;
    missing_count INTEGER := 0;
BEGIN
    -- Check each expected table
    FOREACH expected_table IN ARRAY expected_tables
    LOOP
        SELECT EXISTS (
            SELECT 1 FROM information_schema.tables 
            WHERE table_schema = 'platform_core' 
            AND table_name = expected_table
        ) INTO table_exists;
        
        IF NOT table_exists THEN
            missing_tables := array_append(missing_tables, expected_table);
            missing_count := missing_count + 1;
        END IF;
    END LOOP;
    
    -- Report status
    IF missing_count = 0 THEN
        RAISE NOTICE 'All deployments platform tables exist - % tables found', array_length(expected_tables, 1);
    ELSE
        RAISE NOTICE 'Missing % deployments platform tables: %', missing_count, array_to_string(missing_tables, ', ');
        RAISE NOTICE 'Creating missing deployments platform tables...';
        
        -- Read and execute the SQL file content
        sql_content := pg_read_file('/docker-entrypoint-initdb.d/sql-files/deployments_platform_tables.sql');
        
        -- Execute the SQL content
        EXECUTE sql_content;
        
        RAISE NOTICE 'Deployments platform tables creation completed';
    END IF;
END $$;
