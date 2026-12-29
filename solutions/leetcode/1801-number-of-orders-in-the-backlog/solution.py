class Solution:
    def getNumberOfBacklogOrders(self,orders):
        from heapq import heappush,heappop
        books=[[],[]]
        for price,qty,side in orders:
            sign=1 if side else -1
            other=books[1-side]
            while qty and other and other[0][0]<=-sign*price:
                key,n=heappop(other)
                matched=min(qty,n)
                qty-=matched
                if n>matched: heappush(other,(key,n-matched))
            if qty: heappush(books[side],(sign*price,qty))
        return sum(n for book in books for _,n in book)%1000000007
