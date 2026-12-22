import heapq
from collections import defaultdict
from typing import List


class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)     # userId -> [(time, tweetId), ...] oldest to newest
        self.following = defaultdict(set)   # userId -> {followeeId, ...}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        # Your own tweets show up in your feed too
        users = self.following[userId] | {userId}

        # Seed the heap with the top (newest tweet) of each user's stack
        heap = []
        for uid in users:
            if uid in self.tweets:
                i = len(self.tweets[uid]) - 1
                time, tweetId = self.tweets[uid][i]
                heap.append((-time, tweetId, uid, i))
        heapq.heapify(heap)

        feed = []
        while heap and len(feed) < 10:
            _, tweetId, uid, i = heapq.heappop(heap)
            feed.append(tweetId)

            # "Pop" that user's stack: push their next most recent tweet
            if i > 0:
                time, nextId = self.tweets[uid][i - 1]
                heapq.heappush(heap, (-time, nextId, uid, i - 1))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)