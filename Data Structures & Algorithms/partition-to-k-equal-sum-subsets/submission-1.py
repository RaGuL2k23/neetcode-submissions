class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        
        total = sum(nums)

        n = len(nums)
        target = total //k 

        if total %k != 0 :
            return False
        nums.sort(reverse=True)

        divisions = [0] * k 
        def rec(i):
            if i == n :
                return True 
            seen = set()
        
            for j in range(k):
                if divisions[j] in seen :
                    continue 
                seen.add(divisions[j])
                if divisions[j] + nums[i] <= target:
                    divisions[j] += nums[i]
                    if rec(i+1):
                        return True 
                    divisions[j] -= nums[i]
                elif divisions[j] == 0 :
                    break 
            return False 
        return rec(0)

            
