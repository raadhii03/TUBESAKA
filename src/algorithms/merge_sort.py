
def merge_sort(data):
    """
    Mengurutkan data menggunakan algoritma Merge Sort.
    Mengembalikan data yang sudah terurut dan jumlah perbandingan.
    """
    comparisons = [0]

    def divide(arr):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2

        left = divide(arr[:mid])
        right = divide(arr[mid:])

        return merge(left, right)

    def merge(left, right):
        result = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            comparisons[0] += 1

            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result

    sorted_data = divide(data.copy())

    return sorted_data, comparisons[0]
