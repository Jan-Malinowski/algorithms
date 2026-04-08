# selection sort O(n^2)

def selection_sort(A):
    for i in range(len(A)):
        min_index=i
        for k in range(i+1, len(A)):
            if A[k] < A[min_index]:
                min_index = k
        A[i], A[min_index] = A[min_index], A[i]
        print(A)

    return A

print(selection_sort([1, 5, 2, 1, 10, 5, 55, 12, 4, 9]))