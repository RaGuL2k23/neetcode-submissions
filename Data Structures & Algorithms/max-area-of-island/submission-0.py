class Solution:
    def __init__(self):
        self.count =  0 
        self.maxCount = 0 
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        row , col = len(grid) , len(grid[0])

        def dfs(r,c): # this will mark all nearby islands 
            # converted to water so not included in counting islands 

            if ( r< 0 or r >= row or c < 0 or c >= col or grid[r][c] != 1  ):
                return 

            grid[r][c] = 0
            self.count += 1 
            for dr , dc in directions:
                dfs(r+dr,c+dc) 
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1: 
                    self.count = 0 
                    dfs(r,c)
                    print(self.count)
                    self.maxCount = max(self.maxCount , self.count)
        return self.maxCount