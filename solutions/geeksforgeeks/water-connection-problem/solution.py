class Solution:
    def solve(self, n, p, a, b, d):
        outgoing = {}
        incoming = set()

        for i in range(p):
            outgoing[a[i]] = (b[i], d[i])
            incoming.add(b[i])

        tanks = []
        for house in outgoing:
            if house not in incoming:
                tanks.append(house)

        result = []
        for tank in tanks:
            curr = tank
            min_d = float('inf')
            while curr in outgoing:
                nxt, diam = outgoing[curr]
                if diam < min_d:
                    min_d = diam
                curr = nxt
            tap = curr
            result.append([tank, tap, min_d])

        result.sort(key=lambda x: x[0])
        return result
