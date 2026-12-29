class Solution:
    def earliestLastOcc(self, arr):
        last = {x:i for i,x in enumerate(arr)}
        return min(last, key=last.get)
