class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        seen=set(); stack=[start]
        while stack:
            i=stack.pop()
            if i<0 or i>=len(arr) or i in seen: continue
            if arr[i]==0: return True
            seen.add(i);stack.extend([i-arr[i],i+arr[i]])
        return False
