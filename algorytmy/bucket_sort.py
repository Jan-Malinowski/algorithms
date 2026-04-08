# bucket sort O(n^2)

def insertion_sort(A):
    for i in range(1, len(A)):
        key = A[i]
        j = i-1
        while j >= 0 and key < A[j]:
            A[j+1]=A[j]
            j-=1
        A[j+1]=key

def bucket_sort(A):
    buckets = [[] for _ in range(len(A))]
    max_val=max(A)
    
    for i in range(len(A)):
        normalized=A[i]*1.0/(max_val+1)
        print(normalized, int(len(A)*normalized))
        buckets[int(len(A)*normalized)].append(A[i])

    for bucket in buckets:
        insertion_sort(bucket)

    index=0
    for bucket in buckets:
        for num in bucket:
            A[index]=num
            index+=1

A=[1, 5, 2, 1, 10, 5, 4, 12, 4, 9]
bucket_sort(A)
print(A)