class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for no in nums :
        	freq[no] += 1          # {1:1 , 2: 1 } 

        n = len(nums) 
        arr = [[] for _ in range(n+1)]  # bucket sort 
        for key , no_freq in freq.items():
        	arr[no_freq].append(key)
        ans = []
        for num in arr[::-1]:
        	if len(num) > 0  :
        		ans += reversed(num)
        return ans[:k] 