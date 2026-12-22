class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n 

        for _ in range(m-1): # leave last row 
            newRows = [1]*n 
            for j in range(n-2,-1,-1): #leave last column 
                newRows[j] = newRows[j+1] + row[j]
                #            right + down 
            row = newRows # make current low as last row
        return row[0] 