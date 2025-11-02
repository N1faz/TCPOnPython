import json
import matplotlib.pyplot as plt

with open("bandwidth_results.json") as f:
    data = json.load(f)

# Группируем по block_size
block_sizes = sorted(set(d['block_size'] for d in data))
avg_throughput = []

for size in block_sizes:
    runs = [d['throughput'] for d in data if d['block_size'] == size]
    avg = sum(runs) / len(runs)
    avg_throughput.append(avg / 1024 / 1024)  # перевод в MB/s

plt.plot([s / 1024 for s in block_sizes], avg_throughput, marker='o')
plt.xlabel("Block Size (KB)")
plt.ylabel("Average Throughput (MB/s)")
plt.title("Bandwidth vs Block Size")
plt.grid(True)
plt.show()

