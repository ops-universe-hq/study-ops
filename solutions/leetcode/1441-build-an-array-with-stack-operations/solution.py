class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ans = []
        wanted = set(target)
        for x in range(1, target[-1] + 1):
            ans.append("Push")
            if x not in wanted: ans.append("Pop")
        return ans
