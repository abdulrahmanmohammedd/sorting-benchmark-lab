import random
import time
import matplotlib.pyplot as plt
from sorting import insertion_sort, merge_sort, quick_sort

sizes = [100, 1000, 5000, 10000] 
data_types = ["Random", "Sorted", "Reversed"]

def generate_data(size, dtype):
    if dtype == "Sorted":
        return list(range(size))
    elif dtype == "Reversed":
        return list(range(size, 0, -1))
    return [random.randint(0, size) for _ in range(size)]

def measure(func, data):
    start = time.perf_counter()
    func(data)
    return time.perf_counter() - start

results = {dtype: {"Insertion": [], "Merge": [], "Quick": [], "Python sorted": []} for dtype in data_types}

for dtype in data_types:
    print(f"\n--- {dtype} Data ---")
    for n in sizes:
        data = generate_data(n, dtype)
        t_ins = measure(insertion_sort, data)
        t_mrg = measure(merge_sort, data)
        t_qck = measure(quick_sort, data)
        t_py = measure(sorted, data)
        
        results[dtype]["Insertion"].append(t_ins)
        results[dtype]["Merge"].append(t_mrg)
        results[dtype]["Quick"].append(t_qck)
        results[dtype]["Python sorted"].append(t_py)
        print(f"n={n:<6} | Ins: {t_ins:.5f}s | Merge: {t_mrg:.5f}s | Quick: {t_qck:.5f}s | Built-in: {t_py:.5f}s")

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for idx, dtype in enumerate(data_types):
    for name, times in results[dtype].items():
        axes[idx].plot(sizes, times, marker='o', label=name)
    axes[idx].set_title(f"{dtype} Data")
    axes[idx].set_xlabel("Input Size (n)")
    axes[idx].set_ylabel("Time (seconds)")
    axes[idx].legend()
    axes[idx].grid(True)

plt.tight_layout()
plt.savefig("benchmark_chart.png")
print("\nSaved benchmark_chart.png!")