class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        row , col = len(heights) , len(heights[0])
        pac , atl = set(),set()
        dir = [(1,0), (-1,0) , (0,1) , (0, -1)]
        def dfs( r , c , ocean ,):

            ocean.add((r,c))
            curVal = heights[r][c]
            for dr, dc in dir:
              nr = r + dr
              nc = c + dc
            
              if (nr < 0 or nr >= row or
                  nc < 0 or nc >= col or
                  (nr, nc) in ocean or
                  curVal > heights[nr][nc]):
                  continue
            
              dfs(nr, nc, ocean)


        # pacific reaching  heights
        for c in range(col):
            dfs(0 , c , pac , )
            dfs(row-1 , c , atl , )
        
        #atlantic reaching heights 
        for r in range(row):
            dfs(r , 0 , pac )
            dfs(r ,col -1 , atl)
        
        ans = pac.intersection(atl)
        return list(ans) 