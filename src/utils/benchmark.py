
import pandas as pd
import random
import time
import csv
from pathlib import Path
from statistics import mean

from src.algorithms.insertion_sort import insertion_sort
from src.algorithms.merge_sort import merge_sort


BASE_DIR = Path(__file__).resolve().parents[2]
DATASET_PATH = BASE_DIR / "archive" / "postings.csv"
RESULT_PATH = BASE_DIR / "results" / "benchmark_results.csv"

DATA_SIZES = [100, 300, 600, 1000]
REPETITIONS = 3


def load_salary_data():
    print("Membaca dataset LinkedIn...")

    salary_data = []

    for chunk in pd.read_csv(
        DATASET_PATH,
        usecols=["normalized_salary"],
        chunksize=200000
    ):
        values = pd.to_numeric(
            chunk["normalized_salary"],
            errors="coerce"
        )
        salary_data.extend(values.dropna().tolist())

    print(f"Jumlah data gaji valid: {len(salary_data)}")
    return salary_data


def create_test_cases(data, size):
    unique_data = list(set(data))
    sample = random.sample(unique_data, size)
    ascending, _ = merge_sort(sample)

    return {
        "Best Case": ascending,
        "Average Case": sample,
        "Worst Case": ascending[::-1]
    }


def run_benchmark(algorithm, data):
    execution_times = []
    comparisons = 0

    for _ in range(REPETITIONS):
        start_time = time.perf_counter()
        _, comparisons = algorithm(data)
        end_time = time.perf_counter()

        execution_times.append(end_time - start_time)

    return mean(execution_times), comparisons


def main():
    random.seed()

    salary_data = load_salary_data()

    if len(salary_data) < max(DATA_SIZES):
        print("Jumlah data tidak mencukupi.")
        return

    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }

    results = []
    total_tests = len(DATA_SIZES) * 3 * len(algorithms)
    current_test = 0

    for size in DATA_SIZES:
        print(f"\nMenguji ukuran data: {size}")
        test_cases = create_test_cases(salary_data, size)

        for case_name, test_data in test_cases.items():
            for algorithm_name, algorithm in algorithms.items():
                current_test += 1

                execution_time, comparisons = run_benchmark(
                    algorithm,
                    test_data
                )

                result = {
                    "Algorithm": algorithm_name,
                    "Case": case_name,
                    "Data Size": size,
                    "Execution Time (seconds)": execution_time,
                    "Comparisons": comparisons
                }

                results.append(result)

                print(
                    f"[{current_test}/{total_tests}] "
                    f"{algorithm_name} | {case_name} | "
                    f"{execution_time:.8f} detik | "
                    f"{comparisons} perbandingan"
                )

    RESULT_PATH.parent.mkdir(parents=True, exist_ok=True)

    file_exists = RESULT_PATH.exists() and RESULT_PATH.stat().st_size > 0

    with open(
        RESULT_PATH,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:
        fieldnames = [
            "Algorithm",
            "Case",
            "Data Size",
            "Execution Time (seconds)",
            "Comparisons"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        if not file_exists:
            writer.writeheader()

        writer.writerows(results)

    print("\n===================================")
    print("BENCHMARK SELESAI!")
    print(f"{len(results)} hasil baru berhasil ditambahkan.")
    print(f"Lokasi: {RESULT_PATH}")
    print("Hasil eksperimen sebelumnya tetap tersimpan.")
    print("===================================")


if __name__ == "__main__":
    main()
