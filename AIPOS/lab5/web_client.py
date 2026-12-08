import sys
from socket import *

if len(sys.argv) != 4:
    print('Use python WebClient.py server_host server_port filename')
    sys.exit(2)

server_name, server_port, filename = sys.argv[1], int(sys.argv[2]), sys.argv[3]
client_socket = socket(AF_INET, SOCK_STREAM)
client_socket.connect((server_name, server_port))
request = 'GET /{} HTTP/1.1\r\nHost: {}\r\nConnection: close\r\n\r\n'.format(filename, server_name)
client_socket.send(request.encode())

response = b''
while True:
    data = client_socket.recv(1024)
    if not data:
        break
    response += data
print(response.decode(errors='replace'))
client_socket.close()
