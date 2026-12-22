class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        
        i = 0 
        n  = len(nums)
        st = defaultdict(lambda :0)
        for _ in range(min(n , k+1)):
            if st[nums[i]] > 0 :
                return True 
            st[nums[i]] += 1 
            i+=1
        j = 0 
        print(st , i)
        while i < n :
            st[nums[j]] -= 1
            # print(nums[j]  , st , nums[i] )
            if st[nums[i]] > 0  :
                return True 
            st[nums[i]] += 1
            j+=1
            i+=1
        return False 
