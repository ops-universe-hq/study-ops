from collections import deque


def countLuck(matrix, k):
    rows, cols = len(matrix), len(matrix[0])
    start = goal = None
    for r, row in enumerate(matrix):
        for c, cell in enumerate(row):
            if cell == 'M':
                start = (r, c)
            elif cell == '*':
                goal = (r, c)

    queue = deque([start])
    parent = {start: None}
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
    while queue:
        r, c = queue.popleft()
        if (r, c) == goal:
            break
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            nxt = (nr, nc)
            if (0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] != 'X'
                    and nxt not in parent):
                parent[nxt] = (r, c)
                queue.append(nxt)

    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = parent[cell]
    path.reverse()

    wand_waves = 0
    for i, (r, c) in enumerate(path[:-1]):
        options = 0
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] != 'X':
                if i == 0 or (nr, nc) != path[i - 1]:
                    options += 1
        if options > 1:
            wand_waves += 1
    return 'Impressed' if wand_waves == k else 'Oops!'
