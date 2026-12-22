class Solution:
    def trap(self, height: List[int]) -> int:

        i  , j = 0 , len(height)-1
        l_max , r_max , res = height[0] , height[j] , 0 

        while i < j : 
            l_max = max(l_max , height[i])
            r_max = max(r_max , height[j])
            if height[i] < height[j]:
                value = min(l_max , r_max) - height[i]
                if value > 0 :
                    res += value
                i+=1
            else:
                value = min(l_max , r_max ) - height[j]

                if value > 0 :
                    res += value
                j-=1 
        return res