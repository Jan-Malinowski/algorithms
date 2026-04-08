#couting sort O(n+max(n))

def couting_sort(A):
    max_val=max(A)
    cntA = [0]*(max_val+1)

    for i in range(len(A)):
        cntA[A[i]]+=1
    
    for i in range(1, max_val+1):
        cntA[i]+=cntA[i-1]

    ans = [0]*len(A)
    for i in range(len(A)-1, -1, -1):
        v = A[i]
        ans[cntA[v]-1]=v
        cntA[v]-=1
    A[:]=ans

A=[1, 5, 2, 1, 10, 5, 55, 12, 4, 9]
couting_sort(A)
print(A)