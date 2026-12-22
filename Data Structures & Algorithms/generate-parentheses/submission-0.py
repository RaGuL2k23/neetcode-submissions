class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = [] 
        # add paranthesis
        def dfs(o , c, s):
            if  (n) * 2 == len(s):
                res.append(s)
            if o < n:
                dfs(o+1 , c , s+'(')    
            if c < o :
                dfs(o , c+1 , s+')')    
        dfs(0 , 0 , '')
        return res 