import socket

client = socket.socket()
client.connect(('localhost', 5001))
with open("mytext.txt", "rb") as f:
    while chunk := f.read(65536):
        client.sendall(chunk)
client.close()
