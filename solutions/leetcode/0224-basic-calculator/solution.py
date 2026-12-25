class Solution:
    def calculate(self, s):
        stack = []
        total,num,sign = 0,0,1
        for ch in s:
            if ch.isdigit():
                num = num*10+int(ch)
            elif ch == '(':
                stack.append((total,sign))
                total,sign = 0,1
            elif ch in '+-)':
                total += sign*num
                num = 0
                sign = -1 if ch=='-' else 1
                if ch==')':
                    base,factor = stack.pop()
                    total = base+factor*total
        return total+sign*num
