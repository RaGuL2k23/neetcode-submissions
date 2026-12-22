
class Union:
    def __init__(self , n):
        self.parent = [i for i in range(n)]
        
    def find(self , i):
        if self.parent[i] == i:
            return i 
        
        self.parent[i] = self.find( self.parent[i] )
        
        return self.parent[i]
    
        
    def unite(self , x, y ): 
        x_parent = self.find(x)
        y_parent = self.find(y)
        if x_parent == y_parent:
            return False
        
        self.parent[y_parent] = x_parent
        return True 
class DSU(Union):
    def __init__(self,n):
        super().__init__(n) 
        
 
class Solution:
    def numIslands(self, grid ) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dsu = DSU(ROWS * COLS)

        def index(r, c):
            return r * COLS + c

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        islands = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '1':
                    islands += 1
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if (nr < 0 or nc < 0 or nr >= ROWS or
                            nc >= COLS or grid[nr][nc] == "0"
                        ):
                            continue
                        
                        if dsu.unite(index(r, c), index(nr, nc)):
                            islands -= 1
                        print(islands) 
                        
        print(dsu.parent)
        return islands
        