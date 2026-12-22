class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        st = set() 
        # 2 , 1 , 2 , 4 
        # 0   1   2   3  
        prefixSum = 0 
        hash = { 0 : 1 }

        count = 0 

        for no in nums:
          prefixSum += no 
          if (prefixSum - k ) in hash :
              count += hash[prefixSum - k ]
          if prefixSum not in  hash :
              hash[prefixSum] = 0 
          hash[prefixSum] += 1 
        return count
