
import tkinter as tk
from tkinter import ttk, messagebox
import csv
from pathlib import Path
import pandas as pd
import math

import matplotlib
matplotlib.use("TkAgg")

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


BASE_DIR = Path(__file__).resolve().parent.parent
RESULT_PATH = BASE_DIR / "results" / "benchmark_results.csv"
DATASET_PATH = BASE_DIR / "archive" / "postings.csv"

BG = "#F4F6FA"
PRIMARY = "#2879E8"
DARK = "#172B4D"
WHITE = "#FFFFFF"
TEXT = "#334155"
MUTED = "#64748B"


class SortingAnalyzer:

    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Analisis Kompleksitas Algoritma")
        self.root.geometry("1200x760")
        self.root.minsize(1000, 650)
        self.root.configure(bg=BG)

        self.results = []
        self.nav_buttons = {}
        self.table = None

        self.create_layout()
        self.load_results()
        self.show_page("Dasbor")

    def create_layout(self):
        self.sidebar = tk.Frame(
            self.root,
            bg=DARK,
            width=230
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="ANALISIS\nALGORITMA",
            font=("Arial", 19, "bold"),
            fg=WHITE,
            bg=DARK,
            justify="left"
        ).pack(anchor="w", padx=25, pady=(35, 12))

        tk.Label(
            self.sidebar,
            text="TUGAS BESAR AKA",
            font=("Arial", 9, "bold"),
            fg="#94A3B8",
            bg=DARK
        ).pack(anchor="w", padx=25, pady=(0, 40))

        menu_items = [
            ("Dasbor", "▦"),
            ("Algoritma", "◈"),
            ("Eksperimen", "▤"),
            ("Analisis", "▥")
        ]

        for name, symbol in menu_items:
            button = tk.Button(
                self.sidebar,
                text=f"   {symbol}   {name}",
                font=("Arial", 12),
                fg=WHITE,
                bg=DARK,
                activebackground=PRIMARY,
                activeforeground=WHITE,
                relief="flat",
                bd=0,
                anchor="w",
                padx=20,
                pady=15,
                cursor="hand2",
                command=lambda page=name: self.show_page(page)
            )
            button.pack(fill="x", padx=12, pady=3)
            self.nav_buttons[name] = button

        tk.Label(
            self.sidebar,
            text="Perbandingan Insertion Sort\n& Merge Sort",
            font=("Arial", 9),
            fg="#94A3B8",
            bg=DARK,
            justify="left"
        ).pack(side="bottom", anchor="w", padx=25, pady=25)

        self.main = tk.Frame(self.root, bg=BG)
        self.main.pack(
            side="left",
            fill="both",
            expand=True,
            padx=28,
            pady=25
        )

    def clear_page(self):
        for widget in self.main.winfo_children():
            widget.destroy()

        self.table = None

    def page_header(self, title, subtitle):
        tk.Label(
            self.main,
            text=title,
            font=("Arial", 24, "bold"),
            fg=DARK,
            bg=BG
        ).pack(anchor="w")

        tk.Label(
            self.main,
            text=subtitle,
            font=("Arial", 10),
            fg=MUTED,
            bg=BG
        ).pack(anchor="w", pady=(5, 22))

    def show_page(self, page):
        self.clear_page()

        for name, button in self.nav_buttons.items():
            button.configure(
                bg=PRIMARY if name == page else DARK
            )

        if page == "Dasbor":
            self.show_dashboard()
        elif page == "Algoritma":
            self.show_algorithms()
        elif page == "Eksperimen":
            self.show_experiments()
        elif page == "Analisis":
            self.show_analysis()

    def load_results(self):
        if not RESULT_PATH.exists():
            self.results = []
            return

        try:
            with open(
                RESULT_PATH,
                "r",
                encoding="utf-8-sig",
                newline=""
            ) as file:
                self.results = list(csv.DictReader(file))

        except Exception as error:
            messagebox.showerror(
                "Kesalahan",
                f"Gagal membaca hasil eksperimen:\n{error}"
            )
            self.results = []

    def count_salary_data(self):
        if not DATASET_PATH.exists():
            return 0

        total = 0

        try:
            for chunk in pd.read_csv(
                DATASET_PATH,
                usecols=["normalized_salary"],
                chunksize=200000
            ):
                values = pd.to_numeric(
                    chunk["normalized_salary"],
                    errors="coerce"
                )
                total += int(values.notna().sum())

            return total

        except Exception:
            return 0

    def create_stat_card(self, parent, title, value):
        card = tk.Frame(
            parent,
            bg=WHITE,
            padx=20,
            pady=20,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )
        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 10),
            fg=MUTED,
            bg=WHITE
        ).pack(anchor="w")

        tk.Label(
            card,
            text=value,
            font=("Arial", 23, "bold"),
            fg=PRIMARY,
            bg=WHITE
        ).pack(anchor="w", pady=(10, 0))

    def show_dashboard(self):
        self.page_header(
            "Aplikasi Analisis Kompleksitas Algoritma",
            "Perbandingan Kinerja Insertion Sort dan Merge Sort pada Dataset LinkedIn Job Postings."
        )

        stats = tk.Frame(self.main, bg=BG)
        stats.pack(fill="x", pady=(0, 22))

        self.create_stat_card(
            stats,
            "Data Gaji Valid",
            "36.073"
        )

        self.create_stat_card(
            stats,
            "Jumlah Algoritma",
            "2"
        )

        self.create_stat_card(
            stats,
            "Ukuran Pengujian",
            "4"
        )

        self.create_stat_card(
            stats,
            "Total Hasil Eksperimen",
            str(len(self.results))
        )

        intro = tk.Frame(
            self.main,
            bg=WHITE,
            padx=25,
            pady=22
        )
        intro.pack(fill="x", pady=(0, 18))

        tk.Label(
            intro,
            text="Tentang Proyek",
            font=("Arial", 15, "bold"),
            fg=DARK,
            bg=WHITE
        ).pack(anchor="w", pady=(0, 12))

        tk.Label(
            intro,
            text=(
                "Aplikasi ini digunakan untuk menganalisis dan "
                "membandingkan kompleksitas dua algoritma pengurutan, "
                "yaitu Insertion Sort dan Merge Sort.\n\n"
                "Pengujian dilakukan menggunakan data gaji dari "
                "LinkedIn Job Postings dengan beberapa ukuran data "
                "dan kondisi masukan yang berbeda."
            ),
            font=("Arial", 11),
            fg=TEXT,
            bg=WHITE,
            justify="left",
            wraplength=850
        ).pack(anchor="w")

        tk.Label(
            self.main,
            text="Navigasi Aplikasi",
            font=("Arial", 14, "bold"),
            fg=DARK,
            bg=BG
        ).pack(anchor="w", pady=(8, 12))

        quick = tk.Frame(self.main, bg=BG)
        quick.pack(fill="x")

        for name in ["Algoritma", "Eksperimen", "Analisis"]:
            tk.Button(
                quick,
                text=f"Buka {name}",
                font=("Arial", 10, "bold"),
                bg=PRIMARY,
                fg=WHITE,
                activebackground=DARK,
                activeforeground=WHITE,
                relief="flat",
                padx=18,
                pady=12,
                cursor="hand2",
                command=lambda page=name: self.show_page(page)
            ).pack(side="left", padx=(0, 12))

    def show_algorithms(self):
        self.page_header(
            "Informasi Algoritma",
            "Penjelasan metode pengurutan dan kompleksitas waktunya."
        )

        algorithms = [
            (
                "Insertion Sort",
                "O(n)",
                "O(n²)",
                "O(n²)",
                "Insertion Sort bekerja dengan mengambil satu elemen "
                "kemudian menyisipkannya ke posisi yang tepat pada "
                "bagian data yang telah terurut.\n\n"
                "Algoritma ini memiliki performa yang baik ketika "
                "data sudah atau hampir terurut. Namun, kinerjanya "
                "menurun ketika data berada dalam urutan terbalik."
            ),
            (
                "Merge Sort",
                "O(n log n)",
                "O(n log n)",
                "O(n log n)",
                "Merge Sort menggunakan metode Divide and Conquer. "
                "Data dibagi menjadi beberapa bagian kecil, setiap "
                "bagian diurutkan, kemudian digabungkan kembali "
                "menjadi satu urutan yang teratur.\n\n"
                "Kompleksitas waktunya relatif stabil pada berbagai "
                "kondisi masukan."
            )
        ]

        for name, best, average, worst, description in algorithms:
            card = tk.Frame(
                self.main,
                bg=WHITE,
                padx=24,
                pady=20
            )
            card.pack(fill="x", pady=(0, 18))

            tk.Label(
                card,
                text=name,
                font=("Arial", 17, "bold"),
                fg=PRIMARY,
                bg=WHITE
            ).pack(anchor="w")

            complexity = tk.Frame(card, bg=WHITE)
            complexity.pack(anchor="w", pady=12)

            for label, value in [
                ("Kasus Terbaik", best),
                ("Kasus Rata-rata", average),
                ("Kasus Terburuk", worst)
            ]:
                item = tk.Frame(
                    complexity,
                    bg="#EFF6FF",
                    padx=15,
                    pady=10
                )
                item.pack(side="left", padx=(0, 10))

                tk.Label(
                    item,
                    text=label,
                    font=("Arial", 9),
                    fg=MUTED,
                    bg="#EFF6FF"
                ).pack()

                tk.Label(
                    item,
                    text=value,
                    font=("Arial", 13, "bold"),
                    fg=PRIMARY,
                    bg="#EFF6FF"
                ).pack(pady=(5, 0))

            tk.Label(
                card,
                text=description,
                font=("Arial", 10),
                fg=TEXT,
                bg=WHITE,
                justify="left",
                wraplength=850
            ).pack(anchor="w", pady=(5, 0))

    def show_experiments(self):
        self.page_header(
            "Hasil Eksperimen",
            "Tabel riwayat perbandingan hasil pengujian kedua algoritma."
        )

        filter_frame = tk.Frame(
            self.main,
            bg=WHITE,
            padx=18,
            pady=15
        )
        filter_frame.pack(fill="x", pady=(0, 15))

        self.algorithm_var = tk.StringVar(
            value="Semua Algoritma"
        )
        self.size_var = tk.StringVar(
            value="Semua Ukuran"
        )
        self.case_var = tk.StringVar(
            value="Semua Kasus"
        )

        self.create_combo(
            filter_frame,
            "Algoritma",
            self.algorithm_var,
            [
                "Semua Algoritma",
                "Insertion Sort",
                "Merge Sort"
            ]
        )

        self.create_combo(
            filter_frame,
            "Ukuran Data",
            self.size_var,
            [
                "Semua Ukuran",
                "100",
                "300",
                "600",
                "1000"
            ]
        )

        self.create_combo(
            filter_frame,
            "Jenis Kasus",
            self.case_var,
            [
                "Semua Kasus",
                "Kasus Terbaik",
                "Kasus Rata-rata",
                "Kasus Terburuk"
            ]
        )

        tk.Button(
            filter_frame,
            text="Terapkan Filter",
            bg=PRIMARY,
            fg=WHITE,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.filter_results
        ).pack(
            side="left",
            padx=(15, 0),
            pady=(17, 0)
        )

        tk.Button(
            filter_frame,
            text="Muat Ulang Hasil",
            bg="#0F766E",
            fg=WHITE,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.refresh_results
        ).pack(
            side="left",
            padx=(10, 0),
            pady=(17, 0)
        )

        table_frame = tk.Frame(
            self.main,
            bg=WHITE,
            padx=15,
            pady=15
        )
        table_frame.pack(fill="both", expand=True)

        columns = (
            "algorithm",
            "case",
            "size",
            "time",
            "comparisons"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = {
            "algorithm": "Algoritma",
            "case": "Jenis Kasus",
            "size": "Ukuran Data",
            "time": "Waktu Eksekusi (detik)",
            "comparisons": "Jumlah Perbandingan"
        }

        widths = {
            "algorithm": 150,
            "case": 160,
            "size": 110,
            "time": 190,
            "comparisons": 190
        }

        for column in columns:
            self.table.heading(
                column,
                text=headings[column]
            )
            self.table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.table.bind(
            "<<TreeviewSelect>>",
            self.show_selected_result
        )

        self.display_results(self.results)

        tk.Label(
            self.main,
            text="Klik salah satu baris untuk melihat detail hasil eksperimen.",
            font=("Arial", 9),
            fg=MUTED,
            bg=BG
        ).pack(anchor="w", pady=(8, 0))

        self.result_count_label = tk.Label(
            self.main,
            text=f"Total riwayat: {len(self.results)} hasil",
            font=("Arial", 9, "bold"),
            fg=PRIMARY,
            bg=BG
        )
        self.result_count_label.pack(anchor="w", pady=(5, 0))

    def create_combo(self, parent, title, variable, options):
        frame = tk.Frame(parent, bg=WHITE)
        frame.pack(side="left", padx=(0, 12))

        tk.Label(
            frame,
            text=title,
            font=("Arial", 9),
            fg=MUTED,
            bg=WHITE
        ).pack(anchor="w")

        combo = ttk.Combobox(
            frame,
            textvariable=variable,
            values=options,
            state="readonly",
            width=19
        )
        combo.pack(pady=(5, 0))

    def display_results(self, results):
        if self.table is None:
            return

        self.table.delete(
            *self.table.get_children()
        )

        case_names = {
            "Best Case": "Kasus Terbaik",
            "Average Case": "Kasus Rata-rata",
            "Worst Case": "Kasus Terburuk"
        }

        for row in results:
            try:
                execution_time = float(
                    row["Execution Time (seconds)"]
                )
            except (ValueError, TypeError):
                execution_time = 0

            self.table.insert(
                "",
                "end",
                values=(
                    row["Algorithm"],
                    case_names.get(
                        row["Case"],
                        row["Case"]
                    ),
                    row["Data Size"],
                    f"{execution_time:.8f}",
                    row["Comparisons"]
                )
            )

        if hasattr(self, "result_count_label"):
            self.result_count_label.config(
                text=f"Total hasil ditampilkan: {len(results)}"
            )

    def filter_results(self):
        algorithm = self.algorithm_var.get()
        size = self.size_var.get()
        case = self.case_var.get()

        case_names = {
            "Kasus Terbaik": "Best Case",
            "Kasus Rata-rata": "Average Case",
            "Kasus Terburuk": "Worst Case"
        }

        filtered = []

        for row in self.results:
            if (
                algorithm != "Semua Algoritma"
                and row["Algorithm"] != algorithm
            ):
                continue

            if (
                size != "Semua Ukuran"
                and row["Data Size"] != size
            ):
                continue

            if (
                case != "Semua Kasus"
                and row["Case"] != case_names[case]
            ):
                continue

            filtered.append(row)

        self.display_results(filtered)

    def refresh_results(self):
        self.load_results()

        self.algorithm_var.set("Semua Algoritma")
        self.size_var.set("Semua Ukuran")
        self.case_var.set("Semua Kasus")

        self.display_results(self.results)

        messagebox.showinfo(
            "Berhasil",
            f"Data berhasil diperbarui!\n\n"
            f"Total riwayat eksperimen: {len(self.results)} hasil."
        )

    def show_selected_result(self, event=None):
        if self.table is None:
            return

        selected = self.table.selection()

        if not selected:
            return

        values = self.table.item(
            selected[0],
            "values"
        )

        if not values:
            return

        messagebox.showinfo(
            "Detail Eksperimen",
            f"Algoritma: {values[0]}\n"
            f"Jenis Kasus: {values[1]}\n"
            f"Ukuran Data: {values[2]}\n"
            f"Waktu Eksekusi: {values[3]} detik\n"
            f"Jumlah Perbandingan: {values[4]}"
        )

    def show_analysis(self):
        self.page_header(
            "Analisis Hasil Pengujian",
            "Visualisasi perbandingan waktu eksekusi dan jumlah perbandingan."
        )

        if not self.results:
            tk.Label(
                self.main,
                text="Belum ada data eksperimen. Jalankan benchmark terlebih dahulu.",
                font=("Arial", 12),
                fg=MUTED,
                bg=BG
            ).pack(anchor="w")
            return

        df = pd.DataFrame(self.results)

        df["Data Size"] = pd.to_numeric(
            df["Data Size"],
            errors="coerce"
        )

        df["Execution Time (seconds)"] = pd.to_numeric(
            df["Execution Time (seconds)"],
            errors="coerce"
        )

        df["Comparisons"] = pd.to_numeric(
            df["Comparisons"],
            errors="coerce"
        )

        average = df[
            df["Case"] == "Average Case"
        ]

        grouped = average.groupby(
            ["Algorithm", "Data Size"],
            as_index=False
        ).agg({
            "Execution Time (seconds)": "mean",
            "Comparisons": "mean"
        })

        figure = Figure(
            figsize=(9, 7),
            dpi=100
        )

        figure.subplots_adjust(
            hspace=0.55,
            top=0.94,
            bottom=0.09,
            left=0.11,
            right=0.96
        )

        ax1 = figure.add_subplot(311)
        ax2 = figure.add_subplot(312)
        ax3 = figure.add_subplot(313)

        for algorithm in [
            "Insertion Sort",
            "Merge Sort"
        ]:
            selected = grouped[
                grouped["Algorithm"] == algorithm
            ].sort_values("Data Size")

            if not selected.empty:
                ax1.plot(
                    selected["Data Size"],
                    selected["Execution Time (seconds)"],
                    marker="o",
                    label=algorithm
                )

                ax2.plot(
                    selected["Data Size"],
                    selected["Comparisons"],
                    marker="o",
                    label=algorithm
                )

        ax1.set_title("Perbandingan Waktu Eksekusi")
        ax1.set_xlabel("Ukuran Data")
        ax1.set_ylabel("Waktu (detik)")
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        ax2.set_title("Perbandingan Jumlah Perbandingan")
        ax2.set_xlabel("Ukuran Data")
        ax2.set_ylabel("Jumlah Perbandingan")
        ax2.legend()
        ax2.grid(True, alpha=0.3)

        sizes = [100, 300, 600, 1000]

        ax3.plot(
            sizes,
            [n ** 2 for n in sizes],
            marker="o",
            label="O(n²)"
        )

        ax3.plot(
            sizes,
            [n * math.log2(n) for n in sizes],
            marker="o",
            label="O(n log n)"
        )

        ax3.set_title("Pertumbuhan Kompleksitas Teoretis")
        ax3.set_xlabel("Ukuran Data")
        ax3.set_ylabel("Nilai Pertumbuhan")
        ax3.legend()
        ax3.grid(True, alpha=0.3)

        canvas = FigureCanvasTkAgg(
            figure,
            master=self.main
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        analysis_text = tk.Frame(
            self.main,
            bg=WHITE,
            padx=15,
            pady=12
        )
        analysis_text.pack(fill="x", pady=(10, 0))

        tk.Label(
            analysis_text,
            text=(
                "Kesimpulan: Insertion Sort memiliki performa baik "
                "pada data yang sudah terurut, tetapi jumlah "
                "perbandingannya meningkat secara kuadratik pada "
                "kasus rata-rata dan terburuk. Merge Sort memiliki "
                "kompleksitas O(n log n), sehingga lebih stabil "
                "untuk ukuran data yang lebih besar."
            ),
            font=("Arial", 10),
            fg=TEXT,
            bg=WHITE,
            justify="left",
            wraplength=850
        ).pack(anchor="w")


if __name__ == "__main__":
    root = tk.Tk()
    app = SortingAnalyzer(root)
    root.mainloop()
