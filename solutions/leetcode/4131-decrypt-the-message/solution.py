class Solution:
    def decryptMessage(self, s):
        words = []
        for token in s.split():
            word,key = token.split('#')
            shift = 0
            for digit in key:
                shift = (10*shift+int(digit))%26
            words.append(''.join(chr(97+(ord(c)-97-shift)%26) for c in word))
        return ' '.join(words)
