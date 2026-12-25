from collections import defaultdict

class Solution:
    def mostPopularCreator(self, creators: list[str], ids: list[str], views: list[int]) -> list[list[str]]:
        popularity = defaultdict(int)
        best_video = {}

        for c, i, v in zip(creators, ids, views):
            popularity[c] += v
            if c not in best_video:
                best_video[c] = (v, i)
            else:
                max_v, best_i = best_video[c]
                if v > max_v or (v == max_v and i < best_i):
                    best_video[c] = (v, i)

        max_popularity = max(popularity.values())

        result = []
        for c, pop in popularity.items():
            if pop == max_popularity:
                result.append([c, best_video[c][1]])

        return result
