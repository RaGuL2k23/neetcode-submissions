class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        
        count1 = count2 = 0 
        maj1 = maj2 = None 

        for no in nums:
            if count1 == 0 or maj1 == no:
                maj1 = no 
                count1 += 1
            elif count2 == 0 or maj2 == no :
                maj2 = no 
                count2 += 1 
            else :
                count1 -= 1 
                count2 -= 1  
        ans = []
        count1 = count2 =  0 
        for x in nums:
            if maj1 == x :
                count1 += 1 
            elif maj2 == x :
                count2 += 1 
        if count1 > (n//3):
            ans.append(maj1)
        if count2 > (n//3):
            ans.append(maj2)
        
        return ans 

