
-- SELECT ch_upc, COUNT(ch_upc) AS NumOccurrences
-- FROM tb_detail2
-- GROUP BY ch_upc
-- HAVING ( COUNT(ch_upc) > 1 )

SELECT ch_status, COUNT(ch_status) AS NumOccurrences--, max(in_aceNUmber) to get a sample?
FROM tb_canceledNew_admin
    --options:
    WHERE Replace(in_aceNumber,'D','') IN(
        SELECT vc_sku
        FROM tb_detail6
    )
	--AND dt_dateUpdatedHOT > '3/12/18'
GROUP BY ch_status
--HAVING ( COUNT(ch_status) > 0 )
ORDER BY ch_status


--     USE bhs_inventory1 
--     SELECT ch_status, 
--     COUNT(ch_status) AS NumOccurrences, 
--     max(in_aceNUmber)
--     FROM tb_canceledNew_admin
-- --option:
-- WHERE Replace(in_aceNumber,'D','') IN(
--     SELECT vc_sku
--     FROM tb_detail5_admin --changed from tb_detail6 
-- ) 
-- AND [dt_dateUpdated] > '11/7/17' --added this
-- GROUP BY ch_status
-- --HAVING ( COUNT(ch_status) > 0 )
-- ORDER BY ch_status