class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for no in nums :
        	freq[no] += 1          # {1:1 , 2: 1 } 

        n = len(nums)
        arr = [ [] for i in range(n+1) ]
        
        for key , cnt in freq.items():
            arr[cnt].append(key)
                     
        ans = [] 
        for nums in arr[::-1]:
            if len(nums) > 0 :
                ans += nums
        return ans[:k]