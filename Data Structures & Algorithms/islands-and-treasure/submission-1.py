class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        source = []
        row , col = len(grid) , len(grid[0])
        
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 0:
                    source.append((i,j))
        
        q = deque(source)
        
        moves = 0 
        directions = [ (0,1) , (1,0) , (-1 , 0) , (0 , -1) ]
        while q:
            moves +=1 
            for _ in range(len(q)):
                x,y = q.popleft()
                for dx , dy in directions:
                    dx += x ; dy += y 
                    if dx < 0 or dy < 0 or dx >=row or dy >= col : 
                        continue
                    if grid[dx][dy] == 2147483647:
                        grid[dx][dy] = min (grid[dx][dy] , moves)
                        q.append( ( dx , dy ) )
                    
        