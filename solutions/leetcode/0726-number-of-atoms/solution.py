class Solution:
    def countOfAtoms(self, formula):
        import re
        from collections import Counter
        stack = [Counter()]
        for atom,num in re.findall(r'([A-Z][a-z]*|[()])(\d*)',formula):
            n = int(num or 1)
            if atom=='(':
                stack.append(Counter())
            elif atom==')':
                group = stack.pop()
                for a,v in group.items():
                    stack[-1][a] += v*n
            else:
                stack[-1][atom] += n
        return ''.join(a+(str(v) if v>1 else '') for a,v in sorted(stack[0].items()))
