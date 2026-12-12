# Sorting Benchmark Lab

Empirical performance comparison of **Insertion Sort**, **Merge Sort**, **Quick Sort**, and Python's built-in **Timsort (`sorted`)** across Random, Sorted, and Reversed datasets.

## Project Structure
- `sorting.py`: Clean implementations of Insertion Sort, Merge Sort, and Quick Sort.
- `benchmark.py`: Measures execution time using `time.perf_counter()` and generates `benchmark_chart.png`.
- `test_sorting.py`: Unit tests verifying correctness across edge cases.
- `REPORT.md`: Two-page analytical report covering problem, complexity, experiments, and reflection.

## How to Run
```bash
pip install matplotlib
python test_sorting.py
python benchmark.py