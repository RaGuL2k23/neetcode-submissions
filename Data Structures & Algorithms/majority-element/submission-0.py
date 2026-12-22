class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        maj = None 
        count = 0 
        for no in nums:
            if  count == 0  :
                maj = no 
                count += 1 
            elif maj == no :
                count += 1 
            else:
                count -= 1
        return maj  
                