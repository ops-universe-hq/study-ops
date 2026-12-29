class Solution:
    def punishmentNumber(self, n):
        def valid(s, target):
            if not s:
                return target==0
            val = 0
            for i,c in enumerate(s):
                val = val*10+int(c)
                if val>target:
                    break
                if valid(s[i+1:],target-val):
                    return True
            return False
        return sum(i*i for i in range(1,n+1) if i%9 in (0,1) and valid(str(i*i),i))
