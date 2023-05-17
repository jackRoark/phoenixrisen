-- SELECT EXTRACT(DAY FROM NOW()) - 1;
-- SELECT CURRENT_DATE + INTERVAL '1 day';
-- SELECT NOW() - INTERVAL '7 day' dateStart;
-- SELECT NOW() - INTERVAL '1 day' as dateEnd;

-- WITH y AS (
--     WITH x AS (
--         SELECT * FROM MyTable
--     )
--     SELECT * FROM x
-- )
-- SELECT * FROM y
-- ----------------------------
-- WITH x AS 
-- (
--     SELECT * FROM MyTable
-- ), 
-- y AS 
-- (
--     SELECT * FROM x
-- )
-- SELECT * FROM y
-- ----------------------------
-- WITH y 
-- AS
-- (
--   SELECT * 
--   FROM MyTable
--   WHERE [base_condition]
-- ),
-- x
-- AS
-- (
--   SELECT * 
--   FROM y
--   WHERE [something_else]
-- )
-- SELECT * 
-- FROM 


SELECT (NOW() - INTERVAL '7 day')- INTERVAL '2 hours';
SELECT  NOW()                    - INTERVAL '2 hours';