docker exec cn-timescaleDB `
pg_dump -t tb_aotp_all_v2 `
-U postgres postgres `
> c:\temp\dumps\dump_tb_aotp_all_v2.txt