import socket
import subprocess


def displayTVvars(request):
    jsonFromTV = request.get_json()

    tv_ticker = jsonFromTV.get("ticker")  
    coin = jsonFromTV.get("ticker").replace("USDPERP", "")
    tv_side = jsonFromTV.get("side")
    tv_bandUpper = jsonFromTV.get("bandUpper")
    tv_bandLower = jsonFromTV.get("bandLower")

    host_name = socket.gethostname()
    host_ip = socket.gethostbyname(host_name)
    fq = socket.getfqdn()
    name_ex = socket.gethostbyname_ex(socket.gethostname())[-1][-1]

    assdick = [l for l in ([ip for ip in socket.gethostbyname_ex(socket.gethostname())[2] if not ip.startswith("127.")][:1], [[(s.connect(('8.8.8.8', 53)), s.getsockname()[0], s.close()) for s in [socket.socket(socket.AF_INET, socket.SOCK_DGRAM)]][0][1]]) if l][0][0]

    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(('8.8.8.8', 1))  # connect() for UDP doesn't send packets
    local_ip_address = s.getsockname()[0]

    from pif import get_public_ip
    pifpif = get_public_ip()

    # https://www.ipify.org/
    from requests import get

    ip = get('https://api.ipify.org').text
    # print('My public IP address is: {}'.format(ip))

    list_4items = (
              f'tv_ticker:    {tv_ticker}            <BR>'
              f'coin:  {coin}                        <BR>'
              f'tv_side:  {tv_side}                  <BR>'
              f'tv_bandLower:  {tv_bandLower}        <BR>'
              f'tv_bandUpper:  {tv_bandUpper}        <BR>'
              f'host_name:  {host_name}              <BR>'
              f'host_ip:  {host_ip}                  <BR>'
              f'getfqdn:  {fq}                       <BR>'
              f'name_ex:  {name_ex}                  <BR>'
              f'assdick:  {assdick}                  <BR>'
              f'local_ip_address:  {local_ip_address}<BR>'
              f'pifpif:  {pifpif}                    <BR>'
              f'ip:  {ip}                            <BR>'
              )
    mySeparator = "<BR>"
    # list_4itemsBreaks = mySeparator.join(list_4items)
    # list_4itemsBreaks = list_4items.replace(":", "<BR>")
    return  list_4items



#  displayTVvars("request")
