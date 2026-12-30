class Solution:
    def wifiRange(self, s, x):
        end = -1
        for i,c in enumerate(s):
            if c=='1':
                if i-x>end+1:
                    return False
                end = i+x
        return end >= len(s)-1
