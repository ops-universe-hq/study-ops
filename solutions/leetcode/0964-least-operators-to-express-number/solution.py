class Solution:
    def leastOpsExpressTarget(self, x, target):
        k = pos = neg = 0
        while target:
            target,d = divmod(target,x)
            if k==0:
                pos,neg = d*2,(x-d)*2
            else:
                a = min(pos+d*k,neg+(d+1)*k)
                neg = min(pos+(x-d)*k,neg+(x-d-1)*k)
                pos = a
            k += 1
        return min(pos,neg+k)-1
