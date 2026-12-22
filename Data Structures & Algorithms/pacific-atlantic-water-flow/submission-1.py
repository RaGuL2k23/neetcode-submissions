class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        row , col = len(heights) , len(heights[0])
        pac , atl = set(),set()
        dir = [(1,0), (-1,0) , (0,1) , (0, -1)]
        def dfs( r , c , ocean , prev):

            ocean.add((r,c)) 
            prevVal = heights[r][c]
            for dr, dc in dir:
              nr = r + dr
              nc = c + dc
            
              if (nr < 0 or nr >= row or
                  nc < 0 or nc >= col or
                  (nr, nc) in ocean or
                  prevVal > heights[nr][nc]):
                  continue
            
              dfs(nr, nc, ocean, prevVal)


        # pacific reaching  heights
        for c in range(col):
            dfs(0 , c , pac , heights[0][c])
            dfs(row-1 , c , atl , heights[row-1][c] )
        
        #atlantic reaching heights 
        for r in range(row):
            dfs(r , 0 , pac , heights[r][0])
            dfs(r ,col -1 , atl , heights[r][col -1])
        
        ans = pac.intersection(atl)
        return list(ans) 