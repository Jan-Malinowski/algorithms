# Heap sort O(n log n)

# O(log n)
def heapify(A, n, i):
    largest=i
    l=2*i+1
    r=2*i+2

    if l<n and A[l]>A[largest]:
        largest=l
    if r<n and A[r]>A[largest]:
        largest=r
    if largest!=i:
        A[i], A[largest] = A[largest], A[i]
        heapify(A, n, largest)

def heapSort(A):
    for i in range(len(A)//2-1, -1, -1):
        heapify(A, len(A), i)

    for i in range(len(A)-1, 0, -1):
        A[i], A[0] = A[0], A[i]
        heapify(A, i, 0)

A = [1, 4, 5, 6, 2, 3, 4, 10, 12, 4, 15]
heapSort(A)
print(A)