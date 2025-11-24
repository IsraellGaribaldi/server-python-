# importa o modulo socket
from socket import * # usado pra comunicação via rede 
import sys # usado para encerrar o programa

serverSocket = socket(AF_INET, SOCK_STREAM) 

# prepara o socket do servidor
serverPort = 5500 # porta que vai ser usada 
serverSocket.bind(('', serverPort)) 
serverSocket.listen(1)

while True:
    # Estabelece a conexão
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()

    try:
        # Recebe a requisição HTTP
        message = connectionSocket.recv(1024).decode()
        if not message:
            connectionSocket.close()
            continue

        filename = message.split()[1]
        if filename == '/':
            filename = '/index.html'

        # so pra saber qual arquivo ele ta pedindo     
        print("Arquivo solicitado:", filename)

        with open(filename[1:], 'r') as f:
            outputdata = f.read()

        # envia a linha de status do cabeçalho HTTP
        connectionSocket.sendall('HTTP/1.1 200 OK\r\n\r\n'.encode())

        # manda o conteudo do arquivo pro cliente
        connectionSocket.sendall(outputdata.encode())

    except IOError:
        # envia a mensagem de erro 404 se o arquivo não for encontrado
        connectionSocket.sendall('HTTP/1.1 404 Not Found\r\n\r\n'.encode())
        connectionSocket.sendall('<html><body>404 Not Found</body></html>'.encode())
        
    finally:
        # Fecha a conexão 
        connectionSocket.close()

serverSocket.close()
sys.exit() # encerra o programa


