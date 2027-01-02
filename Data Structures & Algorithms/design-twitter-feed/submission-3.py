from collections import defaultdict
class Twitter:

    def __init__(self):
        self.following_list = defaultdict(set)
        self.tweet_count = 0
        self.tweet_stack = defaultdict(list)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet_stack[userId].append((self.tweet_count, tweetId))
        self.tweet_count += 1


    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        maxHeap = []
        sources = self.following_list[userId]
        sources.add(userId)

        # build max Heap
        # maxHeap: (-count, userId, tweetId, tweet index)
        for src in sources:
            stack = self.tweet_stack[src]
            if stack:
                idx = len(stack) - 1
                count, tweetId = stack[idx]
                heapq.heappush(maxHeap, (-count, src, tweetId, idx))
        
        # append max element (most recent)
        while maxHeap and len(feed) < 10:
            count, src, tweetId, idx = heapq.heappop(maxHeap)
            feed.append(tweetId)

            # put the next element in the stack --> max Heap
            if idx > 0:
                idx -= 1 
                stack = self.tweet_stack[src]
                new_count, new_tweetId = stack[idx]  
                heapq.heappush(maxHeap, (-new_count, src, new_tweetId, idx)) 

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        # prevents dup attempt and self-follows
        if (followeeId not in self.following_list[followerId] and
            followerId != followeeId):
            self.following_list[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following_list[followerId]:
            self.following_list[followerId].remove(followeeId)
        
