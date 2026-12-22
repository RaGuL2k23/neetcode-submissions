class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0 
        for i in range(32):
            if (1 << i) & n : # if 1 found in i position of n 
                res +=1 << (31 - i )
        return res 
