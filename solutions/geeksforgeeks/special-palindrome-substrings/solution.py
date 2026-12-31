class Solution:
    def specialPalindrome(self, s1, s2):
        n,m = len(s1),len(s2)
        best = n+1
        for k in range(n-m+1):
            cost = 0
            for i in range((n+1)//2):
                j = n-1-i
                a = s2[i-k] if k<=i<k+m else None
                b = s2[j-k] if k<=j<k+m else None
                if a and b and a!=b:
                    break
                c = a or b
                if c:
                    cost += (s1[i]!=c)+(i!=j and s1[j]!=c)
                else:
                    cost += s1[i]!=s1[j]
            else:
                best = min(best,cost)
        return best if best<=n else -1
