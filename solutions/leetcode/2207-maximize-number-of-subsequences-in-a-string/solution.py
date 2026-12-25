class Solution:
    def maximumSubsequenceCount(self, text: str, pattern: str) -> int:
        a,b=pattern;seen=ans=0
        for c in text:
            if c==b:ans+=seen
            if c==a:seen+=1
        return ans+max(text.count(a),text.count(b))
