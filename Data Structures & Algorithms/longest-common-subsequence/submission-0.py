class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # draw a 2d matrix use 2d dp 
        dp = [ [0]*(len(text2)+1) for _ in range(len(text1)  + 1 )]

        for i in range(len(text1) -1 , -1 , -1 ) :

            for j in range(len(text2) -1 , -1 , -1 ):

                if text1[i] == text2[j] :
                    dp[i][j] = 1 + dp[i+1][j+1] # diagnol 
                else:
                    dp[i][j]  = max(dp[i+1][j] , dp[i][j+1]) 
                    # else max of right or down 
        return dp[0][0]
            

