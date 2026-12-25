from typing import List

class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        happiness.sort(reverse=True)
        total_happiness = 0
        for i in range(k):
            current_happiness = happiness[i] - i
            if current_happiness > 0:
                total_happiness += current_happiness
            else:
                break
        return total_happiness
