from collections import deque

class Solution:
    def isTransformable(self, s: str, t: str) -> bool:
        indices = [deque() for _ in range(10)]
        for i, ch in enumerate(s):
            indices[int(ch)].append(i)

        for ch in t:
            d = int(ch)
            if not indices[d]:
                return False

            # Check if any smaller digit appears before the first occurrence of `d` in `s`
            for smaller in range(d):
                if indices[smaller] and indices[smaller][0] < indices[d][0]:
                    return False

            indices[d].popleft()

        return True
