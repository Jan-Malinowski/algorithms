# insertion sort O(n^2)
def insert_sort(A):
    for i in range(1, len(A)):
        key = A[i]
        j = i-1
        while j >= 0 and key < A[j]:
            A[j+1]=A[j]
            j-=1
        A[j+1]=key
        print(A)

    return A

print(insert_sort([1, 5, 2, 1, 10, 5, 55, 12, 4, 9]))