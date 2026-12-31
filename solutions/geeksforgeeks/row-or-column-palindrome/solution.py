class Solution:
    def palindromeRowOrCol(self, arr):
        for tag,rows in [('r',arr),('c',zip(*arr))]:
            for i,r in enumerate(rows):
                if r==r[::-1]:
                    return f'{i} {tag}'
        return '-1'
