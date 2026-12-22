class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row,col = len(grid) , len(grid[0])
        # A multiple-source BFS works in the same way as a standard
        # BFS, except that instead of starting with a single node, 
        #you place all of your sources (A's) in the queue
        # at the start
        visit = set()
        q = deque()
        fresh_count = 0 

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    q.append((r,c))
                    visit.add((r,c))
                if grid[r][c] == 1:
                    fresh_count += 1 

        directions = [(1,0) , (0,1) , (-1,0) , (0,-1)]

        #add to queue and visit set 
        def add(r,c):
            if (r < 0 or r >= row or c < 0 or c >= col 
            or (r,c) in visit or grid[r][c] == 0):
                return False
            grid[r][c] = 2 
            visit.add((r,c))
            q.append((r,c))
            return True

        minutes = -1 
        # simply if there are no fresh oranges why go and count minutes just return 0 
        if fresh_count ==  0 :
            return 0 
        while  q: # we need to find the exact minute (or min naturally)
            for _ in range(len(q)): # where all oranges are rotten so in order to check just 
                r, c = q.popleft() # check for remaining good oranges if not then all are rotten 
                for dr , dc in directions:
                   if add(dr+r , dc+c):
                        fresh_count -= 1 
            minutes+=1 
            

        return minutes  if fresh_count == 0 else -1 
