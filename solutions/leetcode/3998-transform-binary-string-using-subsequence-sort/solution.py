class Solution:
    def transformStr(self, s, strs):
        zeros = s.count('0')
        def valid(t):
            need = zeros-t.count('0')
            if not 0 <= need <= t.count('?'):
                return False
            balance = 0
            for a,b in zip(s,t):
                if b == '?' and need:
                    need -= 1
                    b = '0'
                balance += (b=='0')-(a=='0')
                if balance < 0:
                    return False
            return True
        return [valid(t) for t in strs]
