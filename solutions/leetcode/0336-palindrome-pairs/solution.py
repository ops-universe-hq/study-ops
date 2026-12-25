class Solution:
    def palindromePairs(self, words: List[str]) -> List[List[int]]:
        mp={w:i for i,w in enumerate(words)};ans=[]
        for i,w in enumerate(words):
            for k in range(len(w)+1):
                a,b=w[:k],w[k:]
                if a==a[::-1]:
                    j=mp.get(b[::-1],-1)
                    if j>=0 and j!=i:ans.append([j,i])
                if k<len(w) and b==b[::-1]:
                    j=mp.get(a[::-1],-1)
                    if j>=0 and j!=i:ans.append([i,j])
        return ans
