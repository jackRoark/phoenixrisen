from deta import Deta
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_eins')
import config

deta = Deta(config.deta_key)
db = deta.Base("db_signals")


def dbPut(signalID, jsonFromTV):
    # join the key for deta with my json content
    keyAndJson = {"key": signalID, "jsonFromTV": jsonFromTV}

    # putResponse = keyAndJson
    # put(data, key, *, expire_in, expire_at)
    putResponse = db.put(keyAndJson)
    return putResponse

def dbGet(signalID):
    # get(key: str)
    getResponse = db.get(signalID)
    return getResponse



thisSignalID = 'SUSHIUSDT_241217-1459_eins'

thisJsonFromTv = {
  "ticker": "DOGEUSDT.P",
  "side": "long",
  "thisTimeBarClose": "2023.04.05 15:10:00",
  "bandUpper": "0.0970172221",
  "close": "0.09541",
  "bandLower": "0.0897847225"
}

# print(dbPut(thisSignalID, thisJsonFromTv))
print(dbGet(thisSignalID))