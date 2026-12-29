class Solution:
    def subdomainVisits(self,cpdomains):
        from collections import Counter
        counts=Counter()
        for item in cpdomains:
            n,s=item.split()
            parts=s.split('.')
            for i in range(len(parts)):
                counts['.'.join(parts[i:])]+=int(n)
        return [f'{n} {s}' for s,n in counts.items()]
