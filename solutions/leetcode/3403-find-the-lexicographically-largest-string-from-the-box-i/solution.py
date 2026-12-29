class Solution:
    def answerString(self, word, numFriends):
        if numFriends==1:
            return word
        size = len(word)-numFriends+1
        return max(word[i:i+size] for i in range(len(word)))
