class Solution:
    def score(self, cards, x):
        from collections import Counter
        a = Counter(s[1] for s in cards if s[0]==x and s[1]!=x)
        b = Counter(s[0] for s in cards if s[1]==x and s[0]!=x)
        both = cards.count(x+x)
        def table(freq):
            n = sum(freq.values())
            peak = max(freq.values(),default=0)
            return [min((n+i)//2,n+i-max(peak,i)) for i in range(both+1)]
        return max(u+v for u,v in zip(table(a),reversed(table(b))))
