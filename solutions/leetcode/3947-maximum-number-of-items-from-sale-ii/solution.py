class Solution:
    def maximumSaleItems(self, items, budget):
        n = len(items)
        freq = [0]*(n+1)
        for f,p in items:
            freq[f] += 1
        gains = [0]*(n+1)
        for f in range(1,n+1):
            if freq[f]:
                gains[f] = sum(freq[f::f])-1
        cheap = min(p for _,p in items)
        total = 0
        for f,p in sorted(items,key=lambda item:item[1]):
            if p >= 2*cheap or p > budget:
                break
            count = min(gains[f],budget//p)
            total += 2*count
            budget -= p*count
        return total+budget//cheap
