import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        points = [ ( -x**2 - y**2  , (x,y) ) for x,y in points ]
        maxHeap = []
        for point in points:
            if len(maxHeap) < k:
                heapq.heappush(maxHeap, point)
            else:
                heapq.heappushpop(maxHeap , point)
        return [ heapq.heappop(maxHeap)[1] for _ in range(k)]
            
