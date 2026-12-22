class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row , col = len(grid) , len(grid[0])
        arr = []
        visited = set()
        q = deque()

        fresh_cnt = 0
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 2 :
                    q.append((i,j))
                    visited.add((i,j))
                elif grid[i][j] == 1:
                    fresh_cnt += 1 

        directions = [(0,1) , (1,0) , (-1,0) , (0,-1)]
        minutes = 0 
        while q and fresh_cnt >  0 :
            for _ in range(len(q)):
                i,j = q.popleft()
                for di , dj in directions:
                    di += i 
                    dj += j 
                    if (di,dj) in visited or di < 0 or dj <0 or di == row or dj ==  col or grid[di][dj] != 1 :
                        continue  
                    grid[di][dj] = 2 
                    fresh_cnt -= 1 
                    q.append((di,dj))
            minutes += 1 
        return minutes if fresh_cnt == 0 else -1  
