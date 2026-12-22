class Solution:
    def trap(self, height: List[int]) -> int:

        i  , j = 0 , len(height)-1
        l_max , r_max , res = height[0] , height[j] , 0 

        while i<j:
            if height[i] < height[j]:
                i+=1 
                l_max = max(l_max, height[i])
                res += l_max - height[i]
            else:
                j-=1 
                r_max = max(r_max , height[j])
                res += r_max - height[j]
        return res 