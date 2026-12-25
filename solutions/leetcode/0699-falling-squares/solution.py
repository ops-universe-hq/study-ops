class Solution:
    def fallingSquares(self, positions):
        heights = []
        ans = []
        high = 0
        for x,size in positions:
            y = x+size
            base = max((h for l,r,h in heights if l<y and r>x),default=0)
            heights.append((x,y,base+size))
            high = max(high,base+size)
            ans.append(high)
        return ans
