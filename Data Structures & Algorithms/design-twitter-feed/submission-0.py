class Twitter:

    def __init__(self):
        self.count  = 0 # to track latest tweet among all  
        self.tweetMap = defaultdict(list) # [count,tweetId]
        self.followeeMap = defaultdict(set) # [userId] which an user follow
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.count, tweetId ])
        self.count -= 1 

    def getNewsFeed(self, userId: int) -> List[int]:
        minHeap = []
        res = [] 
        self.followeeMap[userId].add(userId)
        for fid in self.followeeMap[userId]: 
            if fid in self.tweetMap:
                idx = len(self.tweetMap[fid]) -1 
                count , tweetId = self.tweetMap[fid][idx]
                minHeap.append([count, tweetId, fid,  idx - 1  ])
        heapq.heapify(minHeap)
        while minHeap and len(res) < 10:
            _ , tid , fid, idx = heapq.heappop(minHeap)
            res.append(tid)
            if idx >= 0:
                cnt , tid = self.tweetMap[fid][idx]
                heapq.heappush(minHeap , [cnt , tid , fid,  idx -1])
        self.followeeMap[userId].discard(userId)
        return res 

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followeeMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followeeMap[followerId].discard(followeeId)