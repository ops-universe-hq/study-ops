class Solution:
    def numberOfAlternatingGroups(self, colors, k):
        count = 0
        run = 1
        n = len(colors)
        for i in range(1,n+k-1):
            run = run+1 if colors[i%n]!=colors[(i-1)%n] else 1
            count += run>=k
        return count
