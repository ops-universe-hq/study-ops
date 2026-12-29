class Solution:
    def suggestedProducts(self,products,searchWord):
        from bisect import bisect_left
        products.sort()
        ans=[]
        for i in range(1,len(searchWord)+1):
            s=searchWord[:i]
            j=bisect_left(products,s)
            ans.append([w for w in products[j:j+3] if w.startswith(s)])
        return ans
