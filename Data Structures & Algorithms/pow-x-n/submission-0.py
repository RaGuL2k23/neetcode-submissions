class Solution:
    def myPow(self, x: float, n: int) -> float:
        #logn 
        # 2^ 10 means    2^5 * 2^ 5 
        if x == 0 :return 0 

        def helper(x,n):
            if n == 1 : return x 
            if n == 0 : return 1
            res = helper(x,n//2)
            res *= res 
            return res * x if n % 2 else res 
        ans = helper(x,abs(n))
        return ans if n > 0 else 1/ans 