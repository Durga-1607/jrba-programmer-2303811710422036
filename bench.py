
# AI-assisted (ChatGPT), checked and tested by me.
import random
import time

from algorithms import binary_search


def run_benchmark():
    sizes = [1_000, 10_000, 100_000, 1_000_000]

    print("Size | List Search | Binary Search | Set Search")
    print("-" * 60)

    for size in sizes:
        numbers = list(range(size))
        number_set = set(numbers)

        targets = [random.randint(0, size - 1) for _ in range(500)]

        start = time.perf_counter()
        for target in targets:
            target in numbers
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            binary_search(numbers, target)
        binary_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            target in number_set
        set_time = time.perf_counter() - start

        print(
            f"{size:>10} | {list_time:.6f}s | "
            f"{binary_time:.6f}s | {set_time:.6f}s"
        )


if __name__ == "__main__":
    run_benchmark()
