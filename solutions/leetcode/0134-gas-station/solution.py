class Solution:
    def canCompleteCircuit(self,gas,cost):
        total=tank=start=0
        for i,(a,b) in enumerate(zip(gas,cost)):
            total+=a-b
            tank+=a-b
            if tank<0: start,tank=i+1,0
        return start if total>=0 else -1
