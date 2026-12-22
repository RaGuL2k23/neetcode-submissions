class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxH = [-s for s in stones]
        heapq.heapify(maxH)
        while len(maxH) > 1:
            first_stone = heapq.heappop(maxH)
            second_stone = heapq.heappop(maxH)
            val = first_stone - second_stone 
            heapq.heappush(maxH,val )
        return -maxH[0]