class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row, col = len(grid) , len(grid[0])
        visit = set()
        q = deque()

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 0 :
                    q.append((r,c,0))
                    visit.add((r,c))

        print(q)
        directions = [(0,1) , (1,0) , (0,-1) , (-1,0)]

                    
        while q:
            for _ in range(len(q)) :
                r,c,moves = q.popleft()
                grid[r][c] = moves # intitally 1st visited then new ones with +1 moves 
                for dr , dc in directions:
                    dr += r 
                    dc += c  
                    if ( dr < 0 or dr >= row or dc < 0 or dc >= col  or (dr,dc) in visit or grid[dr][dc] == -1 ):
                        continue 
                    
                    visit.add((dr,dc))
                    q.append((dr,dc,moves+1))