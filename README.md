# EPQ-Big-O-Notation-Project

This repository holds the Python code, test prototypes, and verification screenshots for my Extended Project Qualification (EPQ). The goal of this project is to test whether textbook Big O notation actually predicts how fast sorting algorithms run on a real laptop, or if hardware limits like CPU caches and RAM change the outcome.

## What Is Inside This Repository

* **`/Prototypes`**: The separate building-block scripts I wrote and tested before combining everything:
  * `generator_test.py` – Creates random lists of integers across different dataset sizes so every algorithm gets a fair race.
  * `insertion_sort_test.py` – My implementation of Insertion Sort {O}(n^2), using `.copy()` so it doesn't alter the raw test data.
  * `merge_sort_test.py` – My recursive implementation of Merge Sort {O}(n \log n) *(next up)*.
* **`/Evidence_Screenshots`**: Terminal screenshots showing my test outputs and verification steps.
* **`big_o_benchmark.py`**: The final main script that races Insertion Sort, Merge Sort, and Python's built-in `sorted()` (Timsort) using `timeit` and plots the speed graphs *(upcoming)*.

## Tools Used
* Python 3 (built in VS Code)
* Standard libraries: `random`, `timeit`, `csv`
* Graphing: `matplotlib`
