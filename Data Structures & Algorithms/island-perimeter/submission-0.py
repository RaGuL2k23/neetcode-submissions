class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])

        dir = [(1,0) , (0,1) , (-1,0) , (0,-1)]
        visited = set()

        def findPerimeter(row,col):
            val = 0 
            if row-1 < 0 or grid[row-1][col] == 0:
                val += 1 
            if col -1 < 0 or  grid[row][col-1] == 0 :
                val += 1 
            if row+1 >= rows or grid[row+1][col] == 0:
                val += 1 
            if col +1 >= cols or grid[row][col+1] == 0 :
                val += 1 
            return val 
        self.res = 0 
        def explore(row,col, perimeter=0):
            
            visited.add((row,col))
            self.res += findPerimeter(row,col)

            for r , c in dir :
                dr = r+row 
                dc = c + col 

                if dr < 0 or dr >= rows or dc < 0 or dc >= cols or \
                grid[dr][dc] == 0 or (dr,dc) in visited :
                    continue  

                explore(dr,dc,perimeter)
            
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 :
                    explore(i,j)
                    return self.res 
