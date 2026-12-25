class Solution:
    def findMajority(self, arr):
        first = second = None
        first_votes = second_votes = 0
        for value in arr:
            if value == first:
                first_votes += 1
            elif value == second:
                second_votes += 1
            elif first_votes == 0:
                first, first_votes = value, 1
            elif second_votes == 0:
                second, second_votes = value, 1
            else:
                first_votes -= 1
                second_votes -= 1

        cutoff = len(arr) // 3
        return sorted(candidate for candidate in (first, second)
                      if candidate is not None and arr.count(candidate) > cutoff)
