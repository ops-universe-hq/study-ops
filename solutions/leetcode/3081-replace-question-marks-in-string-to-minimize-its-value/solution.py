class Solution:
    def minimizeStringValue(self, s):
        from collections import Counter
        from string import ascii_lowercase
        import heapq
        freq = Counter(s)
        heap = [(freq[c],c) for c in ascii_lowercase]
        heapq.heapify(heap)
        letters = []
        for _ in range(freq['?']):
            n,c = heap[0]
            heapq.heapreplace(heap,(n+1,c))
            letters.append(c)
        it = iter(sorted(letters))
        return ''.join(next(it) if c=='?' else c for c in s)
