from socket import *
import sys

# Cria o socket TCP (IPv4 + TCP)
serverSocket = socket(AF_INET, SOCK_STREAM)

serverPort = 6789
# Associa o socket ao endereço e porta
serverSocket.bind(('', serverPort))
# Coloca o servidor em modo de escuta, aceitando 1 conexão por vez
serverSocket.listen(1)

while True:
    print('Ready to serve...')
    # Aceita uma conexão de um cliente
    connectionSocket, addr = serverSocket.accept()

    try:
        # Recebe a requisição HTTP do cliente
        message = connectionSocket.recv(1024).decode()
        # Extrai o nome do arquivo solicitado (ex: /index.html)
        filename = message.split()[1]
        # Abre o arquivo solicitado removendo a barra inicial
        f = open(filename[1:])
        # Lê o conteúdo do arquivo
        outputdata = f.read()

        # Envia a linha de status HTTP 200 indicando sucesso
        connectionSocket.send("HTTP/1.1 200 OK\r\n\r\n".encode())

        # Envia o conteúdo do arquivo byte por byte
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        # Envia quebra de linha para finalizar a resposta
        connectionSocket.send("\r\n".encode())

        # Fecha a conexão com o cliente
        connectionSocket.close()

    except IOError:
        # Caso o arquivo não exista, envia erro 404
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
        connectionSocket.send("<html><body><h1>404 Not Found</h1></body></html>".encode())
        # Fecha a conexão
        connectionSocket.close()

# Encerra o socket do servidor (nunca chega aqui por causa do loop infinito)
serverSocket.close()
sys.exit()