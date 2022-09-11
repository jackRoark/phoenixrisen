$filename = 
docker cp "C:\temp\closedPNL\closedPNL^220611-220708_174937.csv" cn-timescaleDB:/home/postgres/CSVs/closedPNL^220611-220708_174937.csv

# vvvvvvvvvvvvv copy all in local dir to a fold in home dir
docker cp C:/temp/closedPNL/CSVs/. cn-timescaleDB:/home/postgres/CSVs/

'awk "NR == 1 || FNR > 1" ys*.csv


\COPY tb_txsClosedPNL_TEMP from "C:/temp/closedPNL 220611-220708_174937.csv" DELIMITER ',' CSV HEADER;
\COPY tb_txsClosedPNL_TEMP from "$HOME/CSVs/closedPNL^220611-220708_174937.csv" DELIMITER ',' CSV HEADER;

# vvvvvvvvvvvvv "postgres COPY" (don't need backslash)
COPY tb_txsClosedPNL_TEMP from '/home/postgres/CSVs/closedPNL^220611-220708_174937.csv' DELIMITER ',' CSV HEADER;

COPY product(title, department) FROM PROGRAM 'awk FNR-1 ys*.csv | cat' DELIMITER ',' CSV;
COPY tb_txsClosedPNL_TEMP FROM PROGRAM 'awk FNR-1 /home/postgres/CSVs/closedPNL*.csv | cat' DELIMITER ',' CSV;
# ^^^^^^^^^^^^^  only works if no carriage return after last line

# vvvvvvvvvvvvv
rm -r CSVs


# vvvvvvvvvvvvv
COPY tb_txsClosedPNL_TEMP from '/home/postgres/CSVs/closedPNL^220611-220708_174937.csv' DELIMITER ',' CSV HEADER;
COPY tb_txsClosedPNL_TEMP from '/home/postgres/CSVs/closedPNL^220611-220708_174937b.csv' DELIMITER ',' CSV HEADER;
COPY tb_txsClosedPNL_TEMP from '/home/postgres/CSVs/closedPNL_22-05-28_22-07-29__Export^Closed^PNL^History__past3months.csv' DELIMITER ',' CSV HEADER;
COPY tb_txsClosedPNL_TEMP from '/home/postgres/CSVs/closedPNL_220328-220625__Export^Closed^PNL^History.csv' DELIMITER ',' CSV HEADER;
COPY tb_txsClosedPNL_TEMP from '/home/postgres/CSVs/closedPNL_220513-220527^closed^PNL.csv' DELIMITER ',' CSV HEADER;
COPY tb_txsClosedPNL_TEMP from '/home/postgres/CSVs/closedPNL_Export^Closed^PNL^History.csv' DELIMITER ',' CSV HEADER;
COPY tb_txsClosedPNL_TEMP from '/home/postgres/CSVs/closedPNL_testLineEnding.csv' DELIMITER ',' CSV HEADER;
 