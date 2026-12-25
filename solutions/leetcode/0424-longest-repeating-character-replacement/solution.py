class Solution:
    def characterReplacement(self, s, k):
        freq={}
        left=peak=0
        for i,c in enumerate(s):
            freq[c]=freq.get(c,0)+1
            peak=max(peak,freq[c])
            if i-left+1>peak+k:
                freq[s[left]]-=1
                left+=1
        return len(s)-left
