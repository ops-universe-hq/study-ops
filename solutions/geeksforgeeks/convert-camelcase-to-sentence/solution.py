class Solution:
    def amendSentence(self, s):
        return ''.join((' ' if i and c.isupper() else '')+c.lower() for i,c in enumerate(s))
