class Solution:
    def findConvexHull(self, points: list[list[int]]) -> list[list[int]]:
        # Remove duplicates
        pts = list(set(tuple(p) for p in points))
        if len(pts) < 3:
            return []

        pts.sort()

        def cross(o, a, b):
            return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

        # Build lower hull
        lower = []
        for p in pts:
            while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)

        # Build upper hull
        upper = []
        for p in reversed(pts):
            while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
                upper.pop()
            upper.append(p)

        # Concatenate lower and upper hull, but remove the last point of each list because it's repeated at the start of the other
        hull = list(set(lower[:-1] + upper[:-1]))

        if len(hull) < 3:
            return []

        return [list(p) for p in hull]
