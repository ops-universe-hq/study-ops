class Solution:
    def maximumNumber(self, num, change):
        digits = list(num)
        started = False
        for i,x in enumerate(digits):
            y = str(change[int(x)])
            if y > x:
                started = True
                digits[i] = y
            elif started and y < x:
                break
        return ''.join(digits)
