from deta import Deta
deta_key = 'b0n7uuyvvbm_z4QpgunMesciTceqAcyBX3eW47NwWVBK'
deta = Deta(deta_key)
db_signals       = deta.Base("db_signals")
db_ordersCreated = deta.Base("db_ordersCreated")
db_errors        = deta.Base("db_errors")