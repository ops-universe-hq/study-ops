class Solution:
    def countDigitOne(self, n):
        place = 1
        result = 0
        while place <= n:
            cycles, tail = divmod(n+1,10*place)
            result += cycles*place + min(place,max(0,tail-place))
            place *= 10
        return result
