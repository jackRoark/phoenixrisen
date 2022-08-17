
-- to_timestamp(in_spacetime/1000)
-- int(dt.strptime('21.10.01 00:00','%y.%m.%d %H:%M').timestamp())*1000
SELECT EXTRACT(EPOCH FROM TIMESTAMP '2016-10-25T00:14:30.000') 
-- select date_part('epoch', ('21.10.01 00:00' + INTERVAL '180 day')) * 1000 

-- SELECT 
-- extract(epoch from to_timestamp('2016-10-25T00:14:30.000','yyyy-MM-ddTHH24:mi:ss.ms'))