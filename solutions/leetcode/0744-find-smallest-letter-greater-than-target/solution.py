class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        left, right = 0, len(letters) - 1

        # If target is greater than or equal to the last letter,
        # the answer wraps around to the first letter.
        if target >= letters[-1]:
            return letters[0]

        while left < right:
            mid = (left + right) // 2
            if letters[mid] <= target:
                left = mid + 1
            else:
                right = mid

        return letters[left]
