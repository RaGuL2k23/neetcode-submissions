class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_arr = [] 
        l = 0   
        heap = []
        window = 0 
        for i , no in enumerate(nums):
            heapq.heappush(heap , (-no , i)) 
            
            if i+1 >= k:
                while heap[0][1] <= i - k :
                    # to pop off value not withing the window 
                    heapq.heappop(heap)
                max_arr.append(-heap[0][0]) 
            
            
        print(max_arr)
        return max_arr



