class Solution:
    def maxCandies(self, status, candies, keys, containedBoxes, initialBoxes):
        have = set(initialBoxes)
        done = set()
        q = list(have)
        ans = 0
        for i in q:
            if not status[i] or i in done:
                continue
            done.add(i)
            ans += candies[i]
            for j in keys[i]:
                status[j] = 1
                if j in have:
                    q.append(j)
            have.update(containedBoxes[i])
            q.extend(containedBoxes[i])
        return ans
