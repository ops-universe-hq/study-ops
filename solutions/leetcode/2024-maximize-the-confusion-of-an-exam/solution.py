class Solution:
    def maxConsecutiveAnswers(self, answerKey, k):
        best = 0
        for target in 'TF':
            left = changes = 0
            for right,x in enumerate(answerKey):
                changes += x != target
                while changes > k:
                    changes -= answerKey[left] != target
                    left += 1
                best = max(best,right-left+1)
        return best
