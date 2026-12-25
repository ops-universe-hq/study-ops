from collections import Counter
class Solution:
    def lastNonEmptyString(self, s: str) -> str:
        c=Counter(s); m=max(c.values())
        last={ch:i for i,ch in enumerate(s)}
        return ''.join(ch for ch in sorted(c,key=lambda x:last[x]) if c[ch]==m)
