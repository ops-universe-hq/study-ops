class Solution:
    def outerTrees(self, trees: list[list[int]]) -> list[list[int]]:
        def cross_product(p, q, r):
            return (q[0] - p[0]) * (r[1] - q[1]) - (q[1] - p[1]) * (r[0] - q[0])

        if len(trees) <= 1:
            return trees

        trees.sort()

        lower = []
        for p in trees:
            while len(lower) >= 2 and cross_product(lower[-2], lower[-1], p) < 0:
                lower.pop()
            lower.append(p)

        upper = []
        for p in reversed(trees):
            while len(upper) >= 2 and cross_product(upper[-2], upper[-1], p) < 0:
                upper.pop()
            upper.append(p)

        # Remove the last point of each list because it's the starting point of the other list
        result = set(tuple(p) for p in lower + upper)
        return [list(p) for p in result]
