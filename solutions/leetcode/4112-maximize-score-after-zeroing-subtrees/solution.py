class Solution:
    def maxScore(self, parent, op, score):
        children = [[] for _ in parent]
        for i in range(1,len(parent)):
            children[parent[i]].append(i)
        order = [0]
        for i in order:
            order.extend(children[i])
        dp = score.copy()
        for i in reversed(order):
            if children[i]:
                values = [dp[j] for j in children[i]]
                smallest = min(values)
                dp[i] += sum(values)-(smallest if op[i] else min(0,smallest))
        return dp[0]
