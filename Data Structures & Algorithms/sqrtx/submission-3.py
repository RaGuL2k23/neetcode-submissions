class Solution:
    def mySqrt(self, x: int) -> int:
        # 0 to x/2 
        left = 0 
        right = x//2
        res = 0 
        if x <= 1 :
            return x 
        while left <= right :
            mid  = (left+ right) // 2 
            ans = mid *mid 

            if ans <= x:
                left = mid + 1
                res = mid 
            else:
                right = mid - 1 
            # 0 2 => 1 , 1 2 => 1 ,     2 2 => 2 

        return res 
