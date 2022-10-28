ALTER TABLE tb_ohlcv
ADD CONSTRAINT ct_spacetime_coin
UNIQUE (in_spacetime, vc_coin);


SELECT
	in_spacetime, vc_coin ,
	COUNT(in_spacetime) as numOcc,
	COUNT(vc_coin) as numOcc2
FROM tb_ohlcv
GROUP BY in_spacetime, vc_coin 
HAVING ( COUNT(in_spacetime) > 1 )
ORDER BY in_spacetime
LIMIT 10
	

ALTER TABLE tb_test_uniq_name
    ADD CONTRAINT ct_test2
    UNIQUE (ts_opened, vc_symbol)
;


CREATE TABLE tb_test_uniq_name2(
    ts_opened      TIMESTAMPTZ   ,
    ts_closed      TIMESTAMPTZ   ,
    vc_symbol      varchar(25)
      ,   
    CONSTRAINT cs_test UNIQUE (ts_opened, vc_symbol)  
);
ALTER TABLE tb_ohlcv
DROP CONSTRAINT cs_testRightClick;