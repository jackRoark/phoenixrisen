SELECT coin, COUNT(coin) FROM tb_aotp_all GROUP BY coin ORDER BY coin;
SELECT * FROM tb_aotp_all  ORDER BY coin;
SELECT * FROM tb_aotp_eins ORDER BY coin;
SELECT * FROM tb_aotp_zwei ORDER BY coin;
SELECT * FROM tb_aotp_fier ORDER BY coin;

DROP TABLE tb_aotp_all ;
DROP TABLE tb_aotp_eins;
DROP TABLE tb_aotp_zwei;
DROP TABLE tb_aotp_drei;
DROP TABLE tb_aotp_fier;