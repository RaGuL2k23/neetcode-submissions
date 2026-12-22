class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        

        #[-3 , 0 , 1 , 3 , 3, 3]
        n = len(nums)
        ans = [] 

        for i , no in enumerate(nums):
            if i > 0 and nums[i-1] == nums[i]:
                continue

            a = nums[i]

            for j in range(i+1 , n ):
                if j > i+1 and nums[j-1] == nums[j]:
                    continue
                
                st = j + 1
                end = n - 1
                b = nums[j]


                while st < end :

                    tot = a + b + nums[st] + nums[end]

                    if tot > target :
                        end -= 1 
                    elif tot < target :
                        st += 1 
                    else:
                        ans.append([a,b,nums[st] ,nums[end] ])
                        st += 1
                        end -= 1 

                        while st < end and nums[st - 1] == nums[st]:
                            st += 1
        return ans 



