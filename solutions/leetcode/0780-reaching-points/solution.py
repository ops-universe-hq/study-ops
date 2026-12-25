class Solution:
    def reachingPoints(self, sx, sy, tx, ty):
        while tx>sx and ty>sy:
            if tx>ty:
                tx %= ty
            else:
                ty %= tx
        if tx==sx and ty>=sy:
            return (ty-sy)%sx==0
        return ty==sy and tx>=sx and (tx-sx)%sy==0
