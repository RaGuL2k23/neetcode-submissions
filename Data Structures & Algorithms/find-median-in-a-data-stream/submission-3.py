class MedianFinder:

    def __init__(self):
        self.small = [] 
        self.large = [] 

    def addNum(self, num: int) -> None:
        if not self.small:
            heapq.heappush(self.small , -num)
            return
        if num > -self.small[0]:
            heapq.heappush(self.large , num )
        else:
            heapq.heappush(self.small, -num)
            

        # uneven length 
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large , val )
        elif len(self.large) > len(self.small) +1 :
            val = -heapq.heappop(self.large)
            heapq.heappush(self.small , val )

    def findMedian(self) -> float:
        total = len(self.small) + len(self.large)
        if ( total )  % 2 :
            if len(self.small) > len(self.large):
                return - self.small[0]
            else:
                return self.large[0]
        return (-self.small[0] + self.large[0]) / 2
                    
        

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()