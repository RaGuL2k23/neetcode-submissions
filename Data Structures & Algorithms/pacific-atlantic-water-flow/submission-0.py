class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        row , col = len(heights) , len(heights[0])
        pac , atl = set(),set()

        def dfs( r , c , ocean , prev):
            if ( r < 0 or r >= row or c < 0 or c >= col or (r, c) in ocean or prev > heights[r][c] ):
                return 
            ocean.add((r,c))
            dfs(r - 1, c , ocean ,  heights[r][c])
            dfs(r + 1, c , ocean ,  heights[r][c])
            dfs(r , c - 1, ocean ,  heights[r][c])
            dfs(r , c + 1, ocean ,  heights[r][c])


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