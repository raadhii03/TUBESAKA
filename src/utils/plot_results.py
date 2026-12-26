
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np


RESULT_PATH = "results/benchmark_results.csv"
OUTPUT_DIR = Path("results/graphs")


def load_results():
    if not Path(RESULT_PATH).exists():
        raise FileNotFoundError(
            "File benchmark_results.csv belum ditemukan. "
            "Jalankan benchmark terlebih dahulu."
        )

    return pd.read_csv(RESULT_PATH)


def plot_execution_time(df):
    cases = ["Best Case", "Average Case", "Worst Case"]

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    for ax, case in zip(axes, cases):
        subset = df[df["Case"] == case]

        for algorithm in ["Insertion Sort", "Merge Sort"]:
            data = subset[subset["Algorithm"] == algorithm]

            ax.plot(
                data["Data Size"],
                data["Execution Time (seconds)"],
                marker="o",
                label=algorithm
            )

        ax.set_title(case)
        ax.set_xlabel("Ukuran Data")
        ax.set_ylabel("Waktu Eksekusi (detik)")
        ax.grid(True, alpha=0.3)
        ax.legend()

    fig.suptitle("Perbandingan Waktu Eksekusi Algoritma")
    fig.tight_layout()

    fig.savefig(OUTPUT_DIR / "execution_time.png", dpi=300)
    plt.close(fig)


def plot_comparisons(df):
    cases = ["Best Case", "Average Case", "Worst Case"]

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    for ax, case in zip(axes, cases):
        subset = df[df["Case"] == case]

        for algorithm in ["Insertion Sort", "Merge Sort"]:
            data = subset[subset["Algorithm"] == algorithm]

            ax.plot(
                data["Data Size"],
                data["Comparisons"],
                marker="o",
                label=algorithm
            )

        ax.set_title(case)
        ax.set_xlabel("Ukuran Data")
        ax.set_ylabel("Jumlah Perbandingan")
        ax.grid(True, alpha=0.3)
        ax.legend()

    fig.suptitle("Perbandingan Jumlah Operasi Perbandingan")
    fig.tight_layout()

    fig.savefig(OUTPUT_DIR / "comparison_count.png", dpi=300)
    plt.close(fig)


def plot_average_growth(df):
    subset = df[df["Case"] == "Average Case"]

    sizes = sorted(subset["Data Size"].unique())

    insertion = subset[
        subset["Algorithm"] == "Insertion Sort"
    ].sort_values("Data Size")

    merge = subset[
        subset["Algorithm"] == "Merge Sort"
    ].sort_values("Data Size")

    n = np.array(sizes, dtype=float)

    insertion_reference = (
        n ** 2 / sizes[0] ** 2
    ) * insertion["Comparisons"].iloc[0]

    merge_reference = (
        n * np.log2(n) /
        (sizes[0] * np.log2(sizes[0]))
    ) * merge["Comparisons"].iloc[0]

    plt.figure(figsize=(9, 6))

    plt.plot(
        sizes,
        insertion["Comparisons"],
        marker="o",
        label="Insertion Sort (hasil eksperimen)"
    )

    plt.plot(
        sizes,
        merge["Comparisons"],
        marker="o",
        label="Merge Sort (hasil eksperimen)"
    )

    plt.plot(
        sizes,
        insertion_reference,
        linestyle="--",
        label="Referensi pertumbuhan O(n²)"
    )

    plt.plot(
        sizes,
        merge_reference,
        linestyle="--",
        label="Referensi pertumbuhan O(n log n)"
    )

    plt.title("Pertumbuhan Jumlah Perbandingan - Average Case")
    plt.xlabel("Ukuran Data")
    plt.ylabel("Jumlah Perbandingan")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig(OUTPUT_DIR / "complexity_growth.png", dpi=300)
    plt.close()


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = load_results()

    plot_execution_time(df)
    plot_comparisons(df)
    plot_average_growth(df)

    print("Berhasil membuat 3 grafik:")
    print(OUTPUT_DIR / "execution_time.png")
    print(OUTPUT_DIR / "comparison_count.png")
    print(OUTPUT_DIR / "complexity_growth.png")


if __name__ == "__main__":
    main()
