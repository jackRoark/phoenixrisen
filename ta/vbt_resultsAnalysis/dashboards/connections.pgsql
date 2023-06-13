SELECT --*,
pid, query, 
state_change, backend_start,
query, backend_type, 
 wait_event,  wait_event_type, state
FROM pg_stat_activity 
-- WHERE 
-- --     state = 'idle'
-- --     AND
-- --     state_change IS NOT NULL
--     -- AND
--     state_change  < (SELECT NOW() - INTERVAL '5 minutes')
-- --     -- AND
-- --     -- state_change < '2023-06-11T16:37:26.612940+00:00'
--     AND
--     query = 'ROLLBACK'
ORDER BY pid --state_change;backend_start, 

-- SELECT NOW();