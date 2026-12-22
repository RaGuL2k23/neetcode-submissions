class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        visited = set()

        dir = [(1,0) , (-1,0), (0 , 1) , (0, -1)]
        rows , cols = len(grid) , len(grid[0])

        self.res = 0 

        def rec(row , col ):

            visited.add((row,col))
            area= 0 
            for r , c in dir :
                dr = r+row
                dc = c + col 

                if dr < 0 or dc < 0 or dr >= rows or dc >= cols or \
                grid[dr][dc] == 0 or (dr , dc) in visited :
                    continue 
                area += rec(dr,dc)
            return area + 1 
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i,j) not in visited:
                    print(i,j)
                    val = rec(i,j)
                    print(val)
                    self.res = max( val, self.res)
        return self.res 
                
