from collections import deque

class Solution:
	def orangesRot(self, mat):
		if not mat or not mat[0]:
			return 0

		n = len(mat)
		m = len(mat[0])
		queue = deque()
		fresh_count = 0

		for i in range(n):
			for j in range(m):
				if mat[i][j] == 2:
					queue.append((i, j, 0))
				elif mat[i][j] == 1:
					fresh_count += 1

		if fresh_count == 0:
			return 0

		max_time = 0
		directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

		while queue:
			r, c, time = queue.popleft()
			max_time = max(max_time, time)

			for dr, dc in directions:
				nr, nc = r + dr, c + dc
				if 0 <= nr < n and 0 <= nc < m and mat[nr][nc] == 1:
					mat[nr][nc] = 2
					fresh_count -= 1
					queue.append((nr, nc, time + 1))

		return max_time if fresh_count == 0 else -1
