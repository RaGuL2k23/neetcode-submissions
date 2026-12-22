class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        dest = [] #multi sourche dfs

        rows = len(grid) ; cols = len(grid[0])
        freshFruits = 0 
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2 :
                    dest.append((i,j, 0))
                elif grid[i][j] == 1:
                    freshFruits += 1 
        
        # print(dest)

        dir = [(1,0) , (-1,0) , (0,1) , (0,-1)]
        q = deque(dest)
        self.max = 0
        while q :

            row,col,pos = q.popleft()
            self.max = max(self.max , pos)
            for r,c in dir :
                dr = r+row ; dc = c+col ;
                if dr < 0 or dc < 0 or dr >= rows or dc >= cols or \
                grid[dr][dc] != 1:
                    continue
                
                grid[dr][dc] = 2 
                freshFruits -= 1 
                q.append((dr,dc,pos+1))
        print(freshFruits , self.max)
        if freshFruits > 0 :
            return -1 
        return self.max 




