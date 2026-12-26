
def insertion_sort(data):
    """
    Mengurutkan data menggunakan algoritma Insertion Sort.
    Mengembalikan data yang sudah terurut dan jumlah perbandingan.
    """
    arr = data.copy()
    comparisons = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0:
            comparisons += 1

            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key

    return arr, comparisons
