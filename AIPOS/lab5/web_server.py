from socket import *

server_port = 6789
REQUEST_LIMIT = 3

server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)

server_socket.bind(('', server_port))
server_socket.listen(1)

handled = 0

while REQUEST_LIMIT is None or handled < REQUEST_LIMIT:
    print('ready')
    connection_socket, addr = server_socket.accept()
    print('connected with', addr)

    try:
        message = connection_socket.recv(1024).decode()
        print(message.splitlines()[0] if message else '(empty query)')
        filename = message.split()[1]
        f = open(filename[1:], 'rb')
        output_data = f.read()
        f.close()
        connection_socket.send('HTTP/1.1 200 OK\r\n'.encode())
        connection_socket.send('Content-length: {}\r\n'.format(len(output_data)).encode())
        connection_socket.send('Connection: close\r\n\r\n'.encode())
        for i in range(0, len(output_data)):
            connection_socket.send(output_data[i:i + 1])
        connection_socket.close()
        print('Ans: 200 OK', filename)
    except(IOError, IndexError):
        body = '<html><head><title>404 Not Found</title></head>' \
               '<body><h1>404 Not Found</h1></body></html>\r\n'
        connection_socket.send('HTTP/1.1 404 Not Found\r\n'.encode())
        connection_socket.send('Content-Type: text/html; charset=utf-8\r\n'.encode())
        connection_socket.send('Connection: close\r\n\r\n'.encode())
        connection_socket.send(body.encode())
        connection_socket.close()
        print('Ответ: 404 Not Found')
    handled += 1

server_socket.close()
print('Queries processed: ', handled, '-server stopped')