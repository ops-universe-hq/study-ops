from collections import defaultdict, deque
from heapq import nlargest

class Twitter:
    def __init__(self):
        self.posts = defaultdict(lambda: deque(maxlen=10))
        self.follows = defaultdict(set)
        self.time = 0

    def postTweet(self, userId, tweetId):
        self.time += 1
        self.posts[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId):
        users = self.follows[userId] | {userId}
        posts = (p for u in users for p in self.posts[u])
        return [tweet for _, tweet in nlargest(10, posts)]

    def follow(self, followerId, followeeId):
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        self.follows[followerId].discard(followeeId)
