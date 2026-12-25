from typing import List
class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        capacity.sort(reverse=True)
        total=sum(apple)
        for i,c in enumerate(capacity,1):
            total-=c
            if total<=0:return i
