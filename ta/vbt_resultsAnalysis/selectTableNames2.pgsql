-- SELECT * 
-- FROM "tb_aps_230913_231102_aroonHTs"
-- ORDER BY "Start" LIMIT 10;

-- SELECT * 
-- FROM "tb_ta_230913_231102_aroonHTs"
-- ORDER BY "Entry Timestamp" LIMIT 10

SELECT min("Start") as "230913", max("End") as "231102" FROM "tb_aps_230913_231102_aroonHTs";
SELECT min("Start") as "230923", max("End") as "231112" FROM "tb_aps_230923_231112_aroonHTs";
SELECT min("Start") as "231003", max("End") as "231122" FROM "tb_aps_231003_231122_aroonHTs";
SELECT min("Start") as "231013", max("End") as "231202" FROM "tb_aps_231013_231202_aroonHTs";
SELECT min("Start") as "231013", max("End") as "231202" FROM "tb_aps_231023_231212_aroonHTs";

SELECT min("Entry Timestamp") as "230913", max("Entry Timestamp") as "231102" FROM "tb_ta_230913_231102_aroonHTs";
SELECT min("Entry Timestamp") as "230923", max("Entry Timestamp") as "231112" FROM "tb_ta_230923_231112_aroonHTs";
SELECT min("Entry Timestamp") as "231003", max("Entry Timestamp") as "231122" FROM "tb_ta_231003_231122_aroonHTs";
SELECT min("Entry Timestamp") as "231013", max("Entry Timestamp") as "231202" FROM "tb_ta_231013_231202_aroonHTs";
SELECT min("Entry Timestamp") as "231013", max("Entry Timestamp") as "231202" FROM "tb_ta_231023_231212_aroonHTs";


SELECT  COUNT(*) as tb_aps_231102 FROM "tb_aps_230913_231102_aroonHTs";
SELECT  COUNT(*) as tb_aps_231112 FROM "tb_aps_230923_231112_aroonHTs";
SELECT  COUNT(*) as tb_aps_231122 FROM "tb_aps_231003_231122_aroonHTs";
SELECT  COUNT(*) as tb_aps_231202 FROM "tb_aps_231013_231202_aroonHTs";
SELECT  COUNT(*) as tb_aps_231212 FROM "tb_aps_231023_231212_aroonHTs";


tb_ta_230725_230913_aroon
tb_ta_230903_231023_aroon
tb_ta_231013_231202_aroon
