class Solution:
    def shortestPath(self, s):
        x = s.count('E')-s.count('W')
        y = s.count('N')-s.count('S')
        return 'E'*x+'N'*y+'S'*(-y)+'W'*(-x)
