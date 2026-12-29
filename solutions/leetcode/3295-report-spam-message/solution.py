class Solution:
    def reportSpam(self, message, bannedWords):
        banned = set(bannedWords)
        return sum(x in banned for x in message)>=2
