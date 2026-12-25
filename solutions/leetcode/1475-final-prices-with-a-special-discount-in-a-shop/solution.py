class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans = prices[:]
        st = []
        for i, p in enumerate(prices):
            while st and prices[st[-1]] >= p:
                ans[st.pop()] -= p
            st.append(i)
        return ans
