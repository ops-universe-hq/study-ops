class Solution:
    def maxNumOfSubstrings(self, s):
        first = {c:s.index(c) for c in set(s)}
        last = {c:s.rindex(c) for c in first}
        ans = []
        end = -1
        for c,i in sorted(first.items(),key=lambda p:p[1]):
            j = last[c]
            k = i
            while k<=j:
                if first[s[k]]<i:
                    break
                j = max(j,last[s[k]])
                k += 1
            else:
                if i>end:
                    ans.append(s[i:j+1])
                else:
                    ans[-1] = s[i:j+1]
                end = j
        return ans
