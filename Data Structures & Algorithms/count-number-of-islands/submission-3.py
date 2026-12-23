class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        visited = set()
        rows , cols = len(grid) , len(grid[0])
        directions = [(0,1) , (1,0) , (-1,0) , (0,-1)]
        def rec(i,j):

            if (i,j) in visited:
                return 

            visited.add((i,j)) 

            for dr , dc in directions :
                nr,nc = dr+i , dc+j 
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] == "0":
                    continue
                rec(nr,nc) 

        count = 0 
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    rec(i,j) 
                    count += 1 

        return count 
                
