from typing import List
class Solution:
    def numberOfPairs(self, points: List[List[int]]) -> int:
        ans=0
        for i,(ax,ay) in enumerate(points):
            for j,(bx,by) in enumerate(points):
                if i==j or ax>bx or ay<by: continue
                if all(k==i or k==j or not (ax<=x<=bx and by<=y<=ay) for k,(x,y) in enumerate(points)): ans+=1
        return ans
