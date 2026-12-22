class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        L = len(nums) 
        
        nums.sort()
        n = nums
        ans = []
        for i,a in enumerate(nums):
            if i > 0 and a == n[i-1]:
                continue 

            l , r = i+1 , L-1 

            while l < r :
                t = n[l] + n[r] + a 

                if t > 0 :
                    r-=1 
                elif t < 0:
                    l+=1 
                else:
                    ans.append([a,n[l],n[r]])

                    l+=1 
                    while n[l] == n[l-1] and l <r :
                        l+=1 
        return ans 
        # [-1, -1 , 0 , 0 , 0 ,0, 1 ,1 ]


