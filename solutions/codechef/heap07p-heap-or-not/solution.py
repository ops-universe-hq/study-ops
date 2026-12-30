def isMinHeap(A, N):
    return "Yes" if all(A[(i-1)//2]<=A[i] for i in range(1,N)) else "No"
