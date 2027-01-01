def hasPairWithDifference(A,N,B):
    s=set(A)
    return int(len(s)<N if B==0 else any(x+B in s for x in s))
