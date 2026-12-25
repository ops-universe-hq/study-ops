class Solution:
    def maxProduct(self,words):
        sizes={}
        for word in words:
            m=sum(1<<(ord(c)-97) for c in set(word))
            sizes[m]=max(sizes.get(m,0),len(word))
        return max((sizes[a]*sizes[b] for a in sizes for b in sizes if not a&b),default=0)
