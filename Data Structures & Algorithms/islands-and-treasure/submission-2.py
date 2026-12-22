class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows , cols = len(grid) , len(grid[0])
        directions = [[-1,0],[0,1],[1,0],[0,-1]]
        
        treasures = []
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0 :
                    treasures.append((i,j , 1 ))
        q = deque(treasures)
        
        while q:
            i , j , count = q.popleft()
            
            for dr , dc in directions:
                dr += i ; dc += j 
                if dr < 0 or dc < 0 or dr == rows or dc == cols or (
                grid[dr][dc] != 2147483647 ):
                    continue 
                grid[dr][dc] = count
                q.append((dr,dc , count+1 ))
       
                  
                