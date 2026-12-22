class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
         
        res = []
        heap = [] 
        for r , no in enumerate(nums):
            heapq.heappush(heap,(-no , r))

            if r+1 >= k :
                
                while r - heap[0][-1] >= k : 
                    heapq.heappop(heap)
                # print(r , heap[0] , heap)
                res.append(-heap[0][0])
        return res 

            
            
            
            
        