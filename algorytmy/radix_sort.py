# radix sort O(d(n+k))

def couting_sort(A, exp):
    cntA = [0]*10

    for i in range(len(A)):
        index=A[i]//exp
        cntA[index%10]+=1
    
    for i in range(1, 10):
        cntA[i]+=cntA[i-1]

    ans = [0]*len(A)
    for i in range(len(A)-1, -1, -1):
        v = A[i]//exp
        ans[cntA[v%10]-1]=A[i]
        cntA[v%10]-=1
    A[:]=ans

def radix_sort(A):
    max_val=max(A)

    i=1    
    while max_val/i>=1:
        couting_sort(A, i)
        i*=10

A=[152, 144, 328, 122, 168, 128, 65]
radix_sort(A)
print(A)