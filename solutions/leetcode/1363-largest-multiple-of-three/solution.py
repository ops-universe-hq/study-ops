class Solution:
    def largestMultipleOfThree(self, digits):
        digits.sort()
        rem = sum(digits)%3
        if rem:
            same = [x for x in digits if x%3==rem]
            if same:
                digits.remove(same[0])
            else:
                other = [x for x in digits if x%3]
                for x in other[:2]:
                    digits.remove(x)
        if digits and not digits[-1]:
            return '0'
        return ''.join(map(str,reversed(digits)))
