class Solution:
    def shiftingLetters(self, s, shifts):
        delta = [0]*(len(s)+1)
        for a,b,d in shifts:
            delta[a] += 2*d-1
            delta[b+1] -= 2*d-1
        shift = 0
        ans = []
        for i,x in enumerate(s):
            shift += delta[i]
            ans.append(chr(97+(ord(x)-97+shift)%26))
        return ''.join(ans)
