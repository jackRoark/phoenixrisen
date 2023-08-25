docker exec cn-timescaleDB `
pg_dump -t tb_aotp_all `
-U postgres postgres `
> c:\temp\dumps\oh_11.txt