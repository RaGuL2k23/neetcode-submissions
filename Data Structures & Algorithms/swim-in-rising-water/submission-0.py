class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        minHeap = [(grid[0][0] ,0,0)]
        N = len(grid)
        visit = set()

        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        while minHeap:
            cost , r , c  = heapq.heappop(minHeap)
            if r == N-1 and c == N-1:
                return cost 
            
            if (r,c) in visit:
                continue 
            visit.add((r,c))

            for dr , dc in directions:
                dr += r ; dc += c 
                if dr < 0 or dr >= N or dc < 0 or dc >= N or (dr , dc)  in visit :
                    continue 
                heapq.heappush(minHeap,(max(grid[dr][dc] , cost) , dr , dc ))
        