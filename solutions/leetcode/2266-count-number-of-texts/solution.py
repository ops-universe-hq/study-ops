class Solution:
    def countTexts(self, pressedKeys):
        dp = [1]
        for i,c in enumerate(pressedKeys):
            ways = 0
            for j in range(4 if c in '79' else 3):
                if i<j or pressedKeys[i-j]!=c:
                    break
                ways += dp[i-j]
            dp.append(ways%1000000007)
        return dp[-1]
