class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        dest = [] #multi sourche dfs

        rows = len(grid) ; cols = len(grid[0])
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0 :
                    dest.append((i,j, 1))
        
        # print(dest)

        dir = [(1,0) , (-1,0) , (0,1) , (0,-1)]
        q = deque(dest)
         
        while q:

            row,col,path = q.popleft()
            for r , c in dir :
                dr = r+row ; dc = c + col ;
                if dr < 0 or dc < 0 or dr >= rows or dc >= cols or \
                 grid[dr][dc] <= path :
                    continue 
                grid[dr][dc] = path  
                q.append((dr,dc,path+1))
    

