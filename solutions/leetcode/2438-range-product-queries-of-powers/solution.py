class Solution:
    def productQueries(self, n, queries):
        prefix = [0]
        for i in range(n.bit_length()):
            if n>>i&1:
                prefix.append(prefix[-1]+i)
        return [pow(2,prefix[r+1]-prefix[l],1000000007) for l,r in queries]
