import socket
import subprocess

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
          f'host_name:  {host_name}              \n'
          f'host_ip:  {host_ip}                  \n'
          f'getfqdn:  {fq}                       \n'
          f'name_ex:  {name_ex}                  \n'
          f'assdick:  {assdick}                  \n'
          f'local_ip_address:  {local_ip_address}\n'
          f'pifpif:  {pifpif}                    \n'
          f'ip:  {ip}                            \n'
          )
# mySeparator = "\n"
# list_4itemsBreaks = mySeparator.join()
# list_4itemsBreaks = list_4items.r
print(list_4items)