class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums) 
        
        nums.sort()
        ans = []
        print(nums)
        for i , no in enumerate(nums):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            st = i+1 
            end = n-1 
            while st < end :
                b = nums[st]
                c = nums[end]

                tot = no + b + c 
                # print(i,st , end , tot)
                if tot < 0 :
                    st += 1
                elif tot > 0 :
                    end -= 1 
                else :
                    ans.append([no , b , c ])
                    while st < end and st + 1 < n and nums[st] == nums[st+1]:
                        st += 1 
                    st += 1 

        return ans 
        
        # [-1, -1 , 0 , 0 , 0 ,0, 1 ,1 ]


