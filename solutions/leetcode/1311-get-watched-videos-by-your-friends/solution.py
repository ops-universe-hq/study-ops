class Solution:
    def watchedVideosByFriends(self, watchedVideos, friends, id, level):
        from collections import Counter
        seen={id}
        q={id}
        for _ in range(level):
            q={v for u in q for v in friends[u]}-seen
            seen.update(q)
        freq=Counter(x for u in q for x in watchedVideos[u])
        return sorted(freq,key=lambda x:(freq[x],x))
