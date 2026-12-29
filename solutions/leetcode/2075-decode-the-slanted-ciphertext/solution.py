class Solution:
    def decodeCiphertext(self, encodedText, rows):
        cols = len(encodedText)//rows
        return ''.join(encodedText[i+j*(cols+1)] for i in range(cols) for j in range(min(rows,cols-i))).rstrip()
