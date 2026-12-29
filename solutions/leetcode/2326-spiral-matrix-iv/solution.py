class Solution:
    def spiralMatrix(self, m, n, head):
        ans = [[-1]*n for _ in range(m)]
        r = c = 0
        dr,dc = 0,1
        while head:
            ans[r][c] = head.val
            head = head.next
            if not (0<=r+dr<m and 0<=c+dc<n and ans[r+dr][c+dc]==-1):
                dr,dc = dc,-dr
            r += dr
            c += dc
        return ans
