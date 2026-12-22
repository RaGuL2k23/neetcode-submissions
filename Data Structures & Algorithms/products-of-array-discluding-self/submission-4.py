class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pro =  1 
        hasZero = 0 
        for no in nums: 
            if no == 0: 
                hasZero += 1
                continue # better than mul with 1 isn't it 
                
            pro *=  no 
        ans = [] 
        
        if hasZero  > 1 :
            return [0]* len(nums) 
        for no in nums:
            if hasZero:
                if no == 0 :
                    val =  pro  
                else:
                    val = 0 
            else:
                val =  pro // no 
            
                
            ans.append( val )
        return ans 
        