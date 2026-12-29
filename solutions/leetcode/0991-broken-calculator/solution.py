class Solution:
    def brokenCalc(self,startValue,target):
        moves=0
        while target>startValue:
            target=target+1 if target%2 else target//2
            moves+=1
        return moves+startValue-target
