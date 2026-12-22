class Solution:
    def numDecodings(self, s: str) -> int:
        prev , cur = 0 , 1 
        S = len(s)
        for i in range(S):
            next = 0 
            if s[i] != '0':
                next  = cur 
             

            if i > 0 and s[i-1] != '0' and ( s[i-1] == '1' or (s[i-1] == '2' and s[i] <='6') ):
                next  +=  prev 

            prev , cur = cur , next 
            print(cur ,next )
        return cur 