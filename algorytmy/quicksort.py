# Quick sort O(n log n)

def partition(A, l, h):
    pivot = A[h]
    i = l-1
    for j in range(l, h):
        if A[j] <= pivot:
            i += 1
            A[i], A[j] = A[j], A[i]
    A[i+1], A[h] = A[h], A[i+1]
    return i+1

def quick_sort(arr, l, h):
    if l < h:
        p = partition(arr, l, h)
        quick_sort(arr, l, p-1)
        quick_sort(arr, p+1, h)
    return arr

A=[1, 5, 2, 1, 10, 5, 55, 12, 4, 9]
print(quick_sort(A, 0, len(A)-1))
