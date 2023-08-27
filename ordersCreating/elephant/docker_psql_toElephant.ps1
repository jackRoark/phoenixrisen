cat "C:\temp\dumps\dump_tb_aotp_all_v2.txt" `
| `
docker exec -i cn-timescaleDB `
psql postgres://qzpsahis:88TuZB52nnpNkLF-AZ6dGrmmWJkzBCGk@batyr.db.elephantsql.com/qzpsahis
