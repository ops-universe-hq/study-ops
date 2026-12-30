class Solution:
    def longestSubstring(self, s):
        return max(map(len,s.split('0')))
