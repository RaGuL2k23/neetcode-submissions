class Solution:
    def reverse(self, n: int) -> int: 
        minus = 1
        if n < 0 : 
            minus = -1 

        n = abs(n)
        res =  0 
        while n > 0 :
            rem = n % 10 
            res =  res * 10 + rem
            n //= 10 

        res*= minus 

        if -2 ** 31 <= res <= 2 ** 31 -1 :
            return res 
        return 0 
