-- =============================================
-- Integrations Tenant Tables Initialization
-- =============================================
-- This script checks for all integrations tenant tables and creates missing ones
-- =============================================

DO $$
DECLARE
    expected_tables TEXT[] := ARRAY[
        'tenant_integrations',
        'integration_configurations',
        'integration_credentials'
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
            WHERE table_schema = 'tenant_acmecorp' 
            AND table_name = expected_table
        ) INTO table_exists;
        
        IF NOT table_exists THEN
            missing_tables := array_append(missing_tables, expected_table);
            missing_count := missing_count + 1;
        END IF;
    END LOOP;
    
    -- Report status
    IF missing_count = 0 THEN
        RAISE NOTICE 'All integrations tenant tables exist - % tables found', array_length(expected_tables, 1);
    ELSE
        RAISE NOTICE 'Missing % integrations tenant tables: %', missing_count, array_to_string(missing_tables, ', ');
        RAISE NOTICE 'Creating missing integrations tenant tables...';
        
        -- Read and execute the SQL file content
        sql_content := pg_read_file('/docker-entrypoint-initdb.d/sql-files/integrations_tenant_tables.sql');
        
        -- Execute the SQL content
        EXECUTE sql_content;
        
        RAISE NOTICE 'Integrations tenant tables creation completed';
    END IF;
END $$;
