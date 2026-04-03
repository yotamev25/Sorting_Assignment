
import numpy as np
from numpy import random
import time
import statistics as st
import matplotlib.pyplot as plt
import random
import argparse



# Functions:
def partial_shuffle(arr, Noise_level=0.2):
    n = len(arr)
    num_elements_to_shuffle = int(Noise_level * n)

    if num_elements_to_shuffle < 2:
        return

    indices_to_shuffle = random.sample(range(n), num_elements_to_shuffle)
    values = [arr[i] for i in indices_to_shuffle]
    random.shuffle(values)

    for idx, val in zip(indices_to_shuffle, values):
        arr[idx] = val


def insertionsort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def mergesort(arr, l=0, r=None):
    if r is None:
        r = len(arr) - 1
    if l >= r:
        return
    mid = (r + l) // 2
    mergesort(arr, mid + 1, r)
    mergesort(arr, l, mid)
    merge(arr, mid, l, r)


def merge(arr, mid, l, r):
    result = []
    i, j = l, mid + 1

    while i <= mid and j <= r:
        if arr[i] < arr[j]:
            result.append(arr[i])
            i += 1
        else:
            result.append(arr[j])
            j += 1

    while i <= mid:
        result.append(arr[i])
        i += 1
    while j <= r:
        result.append(arr[j])
        j += 1
    arr[l:r + 1] = result


def quicksort(arr, l=0, r=None):
    if r is None:
        r = len(arr) - 1

    if l < r:
        p = partition(arr, l, r)
        quicksort(arr, l, p - 1)
        quicksort(arr, p + 1, r)


def partition(arr, low, high):
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def randomArray(n):
    return [random.randint(1, n) for i in range(n)]


def runtime(sortfunc, arr, n):
    start = time.time()
    sortfunc(arr)
    end = time.time()
    return end - start


def measure_runtimes(sortfunc, n, repetitions, noise_level=None):
    runtimes = []
    if noise_level is None:
        for i in range(repetitions):
            arr = randomArray(n)
            runtimes.append(runtime(sortfunc, arr, repetitions))
        return runtimes
    else:
        for i in range(repetitions):
            arr = list(range(n))
            partial_shuffle(arr, noise_level)
            runtimes.append(runtime(sortfunc, arr, n))
        return runtimes


def entirerun(algoritmes, repetitions, sizes, noise_level=None):
    fig, ax = plt.subplots()
    n_arr = np.array(sizes)

    line_styles = ['-', '--', '-.']

    for idx, algo in enumerate(algoritmes):
        avg_runtimes = []
        std_runtimes = []
        for size in sizes:
            runtimes = measure_runtimes(algo, size, repetitions, noise_level)
            avg_runtimes.append(st.mean(runtimes))
            std_runtimes.append(st.stdev(runtimes))
            algoname = algo.__name__
            print("\tfor length: ", size, "\t ", algoname[:-4], " \tmean: ", avg_runtimes[-1],
                  " \tstandard deviation: ", std_runtimes[-1])
        avg_algo = np.array(avg_runtimes)
        std_algo = np.array(std_runtimes)

        ax.fill_between(n_arr, avg_algo - std_algo, avg_algo + std_algo, alpha=0.2)

        ax.plot(sizes, avg_runtimes, label=algoname[:-4], linewidth=2, marker='o',
                linestyle=line_styles[idx % len(line_styles)], alpha=0.8)
        print("")

    if noise_level is not None:
        title = f'Runtime Comparison (Nearly Sorted, noise= {int(noise_level * 100)}%)'
        ax.set_title(title, fontsize=14)
    else:
        ax.set_title('Runtime Comparison (Random Arrays)', fontsize=14)

    ax.set_xlabel('Array Size (N)', fontsize=12)
    ax.set_ylabel('Average Runtime (seconds)', fontsize=12)
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.legend()
    plt.tight_layout()

# Run Experiments section:
parser = argparse.ArgumentParser()
parser.add_argument('-a', type=int, nargs='+', choices=[3, 4, 5], required=True,
                    help='Which algorithms to compare (only 3, 4, or 5 are allowed)')
parser.add_argument('-s', type=int, nargs='+', required=True,
                    help='Array sizes (e.g., 100 500 3000)')
parser.add_argument('-e', type=int, choices=[1, 2,0], required=True,
                    help='Experiment type / noise level: 1 (5% noise) or 2 (20% noise)')
parser.add_argument('-r', type=int, required=True,
                    help='Number of repetitions (e.g., 20)')
args = parser.parse_args()
algoritmes = args.a
for i in range(len(algoritmes)):
    if algoritmes[i] == 3:
        algoritmes[i] = insertionsort
    elif algoritmes[i] == 4:
        algoritmes[i] = mergesort
    else:
        algoritmes[i] = quicksort

sizes = args.s
noise_level = args.e
noise_level = (((noise_level ** 2) / 2) ** 2) * 4 * 0.05
repetitions = args.r
noise_level = None if noise_level == 0 else noise_level
entirerun(algoritmes, repetitions, sizes, noise_level)
plt.show()




