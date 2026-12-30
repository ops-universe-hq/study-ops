class Solution:
    def multiplyBy11(self, num):
        out = []
        carry = 0
        for c in reversed(num):
            carry,r = divmod(11*int(c)+carry,10)
            out.append(str(r))
        return (str(carry) if carry else '')+''.join(reversed(out))
