import time, socket

def measure_latency():
    start = time.time()
    s = socket.socket()
    s.connect(('localhost', 5001))
    s.close()
    return time.time() - start

latencies = [measure_latency() for _ in range(10)]
avg_latency = sum(latencies) / len(latencies)

print(f"Average latency: {avg_latency:.6f} seconds")
