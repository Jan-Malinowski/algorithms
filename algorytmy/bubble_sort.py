# bubble sort O(n^2)
def bubble_sort(A):
    for i in range(len(A)-1):
        for j in range(len(A)-i-1):
            if(A[j]>A[j+1]):
                A[j], A[j+1] = A[j+1], A[j]

    return A

print(bubble_sort([1, 5, 2, 1, 10, 5, 55, 12, 4, 9]))