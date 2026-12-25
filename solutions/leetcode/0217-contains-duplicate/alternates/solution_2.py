class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        visited = set()
        for item in nums:
            if item in visited:
                return True
            visited.add(item)
        return False
