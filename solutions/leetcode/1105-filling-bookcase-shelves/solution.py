class Solution:
    def minHeightShelves(self,books,shelfWidth):
        dp=[0]
        for i in range(len(books)):
            w=h=0
            best=float('inf')
            for j in range(i,-1,-1):
                w+=books[j][0]
                if w>shelfWidth: break
                h=max(h,books[j][1])
                best=min(best,h+dp[j])
            dp.append(best)
        return dp[-1]
