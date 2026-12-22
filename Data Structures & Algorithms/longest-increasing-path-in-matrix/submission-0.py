class Solution:
    def longestIncreasingPath(self, matrix) -> int:
        if not matrix or not matrix[0]:
            return 0
        rows, cols = len(matrix), len(matrix[0])
        memo = {}
        def dfs(i, j, prevVal): 

            if i < 0 or i >= rows or j < 0 or j >= cols or matrix[i][j] <= prevVal :
                return 0

            if (i,j) in memo:
                return memo[(i,j)]
                
            res = 1 
            res = max( res , 
            1 + dfs(i + 1, j, matrix[i][j]),
            1 + dfs(i - 1, j, matrix[i][j]),
            1 + dfs(i, j + 1, matrix[i][j]),
            1 + dfs(i, j - 1, matrix[i][j]) 
            )

            memo[(i,j)] = res 
            
            return memo[(i,j)]
        maxlen = 1 
        for i in range(rows):
            for j in range(cols):
               maxlen= max(maxlen ,  dfs(i, j, -1 ) )  
        return maxlen