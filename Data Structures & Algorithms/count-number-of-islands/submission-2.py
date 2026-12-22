class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        visited = set()

        dir = [(1,0) , (-1,0), (0 , 1) , (0, -1)]
        rows , cols = len(grid) , len(grid[0])

        self.res = 0 

        def rec(row , col ):

            visited.add((row,col))

            for r , c in dir :
                dr = r+row
                dc = c + col 

                if dr < 0 or dc < 0 or dr >= rows or dc >= cols or \
                grid[dr][dc] == "0" or (dr , dc) in visited :
                    continue 
                rec(dr,dc)
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    rec(i,j)
                    self.res += 1 
        return self.res 
                
