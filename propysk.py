import socket, time, json

block_sizes = [8*1024, 64*1024, 256*1024]
results = []

for block_size in block_sizes:
    for i in range(3):
        client = socket.socket()
        client.connect(('localhost', 5001))

        with open("mytext.txt", "rb") as f:
            start = time.time()
            while chunk := f.read(block_size):
                client.sendall(chunk)
            end = time.time()

        client.close()
        duration = end - start
        throughput = 100 * 1024 * 1024 / duration
        results.append({
            'block_size': block_size,
            'run': i + 1,
            'duration': duration,
            'throughput': throughput
        })

with open("bandwidth_results.json", "w") as f:
    json.dump(results, f, indent=2)
