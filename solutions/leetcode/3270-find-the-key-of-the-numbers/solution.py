class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        a=f'{num1:04d}';b=f'{num2:04d}';c=f'{num3:04d}'
        return int(''.join(min(x,y,z) for x,y,z in zip(a,b,c)))
