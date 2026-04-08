#quicksort 

# def partition(A, l, h):
#     key=A[h]
#     i=l
#     for j in range(l, h):
#         if A[j]<=key:
#             A[j], A[i] = A[i], A[j]
#             i+=1
#     A[h], A[i] = A[i], A[h]
#     return i

# def quicksort(A, l, h):
#     if l<h:
#         k=partition(A, l, h)
#         quicksort(A, l, k-1)
#         quicksort(A, k+1, h)
#     return A

# A=[1, 5, 2, 1, 10, 5, 55, 12, 4, 9]
# quicksort(A, 0, len(A)-1)
# print(A)




# def selectionsort(A):
#     n=len(A)
#     for i in range(n):
#         minel=i
#         for j in range(i+1, n):
#             if A[minel]>A[j]:
#                 minel=j
#         A[i], A[minel] = A[minel], A[i]

# A=[1, 5, 2, 1, 10, 5, 55, 12, 4, 9]
# selectionsort(A)
# print(A)




# def insertionsort(A):
#     n=len(A)
#     for i in range(1, n):
#         j=i
#         while j>0 and A[j-1]>A[j]:
#             A[j-1], A[j] = A[j], A[j-1]
#             j-=1

# A=[1, 5, 2, 1, 10, 5, 55, 12, 4, 9]
# insertionsort(A)
# print(A)




# def coutingsort(A, exp):
#     tab=[0]*10
#     for x in A:
#         tab[(x//exp)%10]+=1

#     for i in range(1, 10):
#         tab[i]+=tab[i-1]

#     ans=[0]*len(A)
#     for i in range(len(A)-1, -1, -1):
#         x=A[i]
#         z=(x//exp)%10
#         ans[tab[z]-1]=x
#         tab[z]-=1

#     A[:]=ans

# def radixsort(A):
#     n=max(A)
#     i=1
#     while n//i>=1:
#         coutingsort(A, i)
#         i*=10

# A=[152, 144, 328, 122, 168, 128, 65]
# radixsort(A)
# print(A)




# def bubblesort(A):
#     n=len(A)
#     for i in range(n):
#         for j in range(n-i-1):
#             if A[j]>A[j+1]:
#                 A[j], A[j+1] = A[j+1], A[j]


# A=[1, 5, 2, 1, 10, 5, 55, 12, 4, 9]
# bubblesort(A)
# print(A)



# def insertionsort(A):
#     n=len(A)
#     for i in range(1, n):
#         j=i
#         while j>0 and A[j-1]>A[j]:
#             A[j-1], A[j] = A[j], A[j-1]
#             j-=1

# def bucketsort(A):
#     m=max(A)+1
#     n=len(A)
#     buckets=[[] for _ in range(n)]

#     for x in A:
#         buckets[int(n*x*1.0/m)].append(x)

#     for bucket in buckets:
#         insertionsort(bucket)

#     k=0
#     for bucket in buckets:
#         for x in bucket:
#             A[k]=x
#             k+=1
        

# A=[1, 5, 2, 1, 10, 5, 4, 12, 4, 9]
# bucketsort(A)
# print(A)




# def merge(A, l, h, mid):
#     L=[0]*(mid-l+1)
#     R=[0]*(h-mid)

#     print(mid-l+1, h-mid)

#     for i in range(mid-l+1):
#         L[i]=A[l+i]
#     for i in range(h-mid):
#         R[i]=A[mid+1+i]

#     print(L, R)


#     i=0
#     j=0
#     k=l
#     ni=len(L)
#     nj=len(R)
#     while(i<ni and j<nj):
#         if L[i]<R[j]:
#             A[k]=L[i]
#             k+=1
#             i+=1
#         else:
#             A[k]=R[j]
#             k+=1
#             j+=1
#     while(i<ni):
#         A[k]=L[i]
#         k+=1
#         i+=1
#     while(j<nj):
#         A[k]=R[j]
#         k+=1
#         j+=1


# def mergesort(A, l, h):
#     if(l<h):
#         mid=l+(h-l)//2
#         mergesort(A, l, mid)
#         mergesort(A, mid+1, h)
#         merge(A, l, h, mid)

# A=[1, 5, 2, 1, 10, 5, 4, 12, 4, 9]
# mergesort(A, 0, len(A)-1)
# print(A)



# def heapify(A, n, i):
#     largest=i
#     l=2*i+1
#     r=2*i+2

#     if l<n and A[l]>A[largest]:
#         largest=l
#     if r<n and A[r]>A[largest]:
#         largest=r
#     if largest!=i:
#         A[i], A[largest] = A[largest], A[i]
#         heapify(A, n, largest)


# def heapsort(A):
#     n=len(A)
#     for i in range(n//2-1, -1, -1):
#         heapify(A, n, i)
#     print(A)
#     for i in range(len(A)-1, 0, -1):
#         A[0], A[i] = A[i], A[0]
#         heapify(A, i, 0)

# A=[1, 5, 2, 1, 10, 5, 4, 12, 4, 9]
# heapsort(A)
# print(A)



def partition(A, l, h):
    pivot=A[h]
    i=l
    for j in range(l, h):
        if pivot>A[j]:
            A[j], A[i] = A[i], A[j]
            i+=1
    A[h], A[i] = A[i], A[h]
    return i

def quicksort(A, l, h):
    if l<h:
        k=partition(A, l, h)
        quicksort(A, l, k-1)
        quicksort(A, k+1, h)
    return A

A=[1, 5, 2, 1, 10, 5, 55, 12, 4, 9]
quicksort(A, 0, len(A)-1)
print(A)