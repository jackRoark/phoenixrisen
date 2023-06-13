SELECT pg_terminate_backend(pid) 
FROM pg_stat_activity 
-- WHERE 
--     state = 'idle' AND
--     query = 'ROLLBACK'
--     state_change IS NOT NULL AND
--     state_change < (SELECT NOW() - INTERVAL '5 minutes');

WHERE 
    -- state_change < '2023-06-11T14:15:25.104673+00:00'
    state_change  < (SELECT NOW() - INTERVAL '56 minutes')



show max_connections;