class Solution:
    def isValid(self, code):
        stack = []
        i = 0
        while i<len(code):
            if i and not stack:
                return False
            if code.startswith('<![CDATA[',i):
                j = code.find(']]>',i+9)
                if not stack or j<0:
                    return False
                i = j+3
            elif code[i]=='<':
                j = code.find('>',i)
                if j<0:
                    return False
                tag = code[i+1:j]
                if tag.startswith('/'):
                    if not stack or stack.pop()!=tag[1:]:
                        return False
                elif 1<=len(tag)<=9 and all('A'<=x<='Z' for x in tag):
                    stack.append(tag)
                else:
                    return False
                i = j+1
            elif stack:
                i += 1
            else:
                return False
        return not stack
