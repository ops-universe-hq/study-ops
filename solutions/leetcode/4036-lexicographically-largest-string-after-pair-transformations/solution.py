class Solution:
    def largestString(self, nums):
        def build(x):
            letters = []
            while x:
                power = min(25,x.bit_length()-1)
                letters.append(chr(97+power))
                x -= 1 << power
            return ''.join(letters)
        return [build(x) for x in nums]
