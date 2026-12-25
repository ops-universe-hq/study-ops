class Solution:
    def smallestGoodBase(self, n):
        value = int(n)
        for power in range(value.bit_length()-1,1,-1):
            lo,hi = 2,1<<((value.bit_length()+power-1)//power)
            while lo<=hi:
                b = (lo+hi)//2
                s = (b**(power+1)-1)//(b-1)
                if s == value:
                    return str(b)
                if s < value:
                    lo = b+1
                else:
                    hi = b-1
        return str(value-1)
