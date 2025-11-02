import socket, hashlib, time

server = socket.socket()
server.bind(('localhost', 5001))
server.listen(5)
print("Server listening on port 5001")

def hash_file(filename):
    h = hashlib.sha256()
    with open(filename, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()

while True:
    conn, addr = server.accept()
    print(f"Connected by {addr}")
    timestamp = int(time.time())
    filename = f"received_{timestamp}.txt"

    with open(filename, 'wb') as f:
        while True:
            data = conn.recv(65536)
            if not data:
                break
            f.write(data)
    conn.close()

    try:
        result = "Integrity OK" if hash_file(filename) == hash_file('mytext.txt') else "Integrity FAIL"
        print(f"{filename}: {result}")
    except FileNotFoundError:
        print(f"{filename}: mytext.txt not found")
