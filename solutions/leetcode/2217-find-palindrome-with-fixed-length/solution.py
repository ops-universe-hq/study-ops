class Solution:
    def kthPalindrome(self, queries: list[int], intLength: int) -> list[int]:
        half=(intLength+1)//2;first=10**(half-1);limit=10**half
        out=[]
        for q in queries:
            x=first+q-1
            if x>=limit:out.append(-1)
            else:
                s=str(x);out.append(int(s+s[-2::-1] if intLength%2 else s+s[::-1]))
        return out
