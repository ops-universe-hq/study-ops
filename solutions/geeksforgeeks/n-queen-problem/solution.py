class Solution:
    def nQueen(self, n):
        solutions = []
        cols = set()
        diag1 = set() # (r + c)
        diag2 = set() # (r - c)

        def backtrack(r, current_solution):
            if r == n:
                solutions.append(list(current_solution))
                return

            for c in range(1, n + 1):
                if c in cols or (r + c) in diag1 or (r - c) in diag2:
                    continue

                cols.add(c)
                diag1.add(r + c)
                diag2.add(r - c)
                current_solution.append(c)

                backtrack(r + 1, current_solution)

                current_solution.pop()
                diag2.remove(r - c)
                diag1.remove(r + c)
                cols.remove(c)

        backtrack(0, [])
        return solutions
