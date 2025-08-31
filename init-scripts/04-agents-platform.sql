-- =============================================
-- Agents Platform Tables Initialization
-- =============================================
-- This script checks for all agents platform tables and creates missing ones
-- =============================================

DO $$
DECLARE
    expected_tables TEXT[] := ARRAY[
        'agents',
        'agent_versions',
        'agent_traits',
        'agent_templates',
        'agent_marketplace',
        'tenant_agent_subscriptions',
        'agent_pricing'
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
        RAISE NOTICE 'All agents platform tables exist - % tables found', array_length(expected_tables, 1);
    ELSE
        RAISE NOTICE 'Missing % agents platform tables: %', missing_count, array_to_string(missing_tables, ', ');
        RAISE NOTICE 'Creating missing agents platform tables...';
        
        -- Read and execute the SQL file content
        sql_content := pg_read_file('/docker-entrypoint-initdb.d/sql-files/agents_platform_tables.sql');
        
        -- Execute the SQL content
        EXECUTE sql_content;
        
        RAISE NOTICE 'Agents platform tables creation completed';
    END IF;
END $$;
