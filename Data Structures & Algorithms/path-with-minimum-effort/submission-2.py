class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        

        heap = [(0,0,0)] #effort , row , col 

        rows = len(heights)
        cols = len(heights[0])

        heapq.heapify(heap)
        directions = [(1,0)  , (0, 1 ) , (-1 , 0 ) , (0, -1 )]
        visited = set()
        # print(heap)
        while heap:
            # print(heap) 
                cur_effort , row , col = heapq.heappop(heap)
                
                if (row , col) == (rows-1,cols-1):
                    return cur_effort
                if (row,col) in visited:
                    continue
                visited.add((row,col))
                for r , c in directions:
                    dr  = r + row
                    dc = c + col 
                    
                    if dr < 0 or dr >= rows or dc < 0 or dc >= cols \
                    or (dr,dc) in visited :
                        continue
                    new_effort = abs(heights[dr][dc] - heights[row][col])
                    effort = max(cur_effort , new_effort)
                    heapq.heappush(heap , (effort , dr , dc ))
                    # print(cur_effort , new_effort , dr , dc )
                    
        
