class Solution:
    def longestCommonPrefix(self, words):
        def lcp(a,b):
            for i,(x,y) in enumerate(zip(a,b)):
                if x!=y:
                    return i
            return min(len(a),len(b))
        n = len(words)
        values = [lcp(a,b) for a,b in zip(words,words[1:])]
        left = [0]*n
        right = [0]*n
        for i,v in enumerate(values):
            left[i+1] = max(left[i],v)
        for i in reversed(range(n-1)):
            right[i] = max(right[i+1],values[i])
        return [max(left[i-1] if i else 0,right[i+1] if i+1<n else 0,lcp(words[i-1],words[i+1]) if 0<i<n-1 else 0) for i in range(n)]
