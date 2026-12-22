class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []

        def rec(i=0,j=0, s=''):
            if len(s) == n*2:
                res.append(s)
                return 
            # print(i , s)
            if i < n:
                rec(i+1 ,j ,s+'(')
            if j < i :
                rec(i,j+1,s+')')
        rec(0)

        return res 
