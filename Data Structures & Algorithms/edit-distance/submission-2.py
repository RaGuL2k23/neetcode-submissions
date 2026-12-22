class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # goal to make word1 equals word2
        
        # compare each char of 2 words 
        # insert (i , j+1) u inserted into so mv indx at word2 
        # delete (i+1 , j) u just ignore that element and skiped 
        # replace (i+1 ,j+1) u assumed it to be same 

        # all these 3 will cost 1 extra  if equal means no cost 


        # draw a 2d matrix for understanding 
        dp = [ [0]*(len(word2) + 1 ) for _ in range(len(word1)+1)]
        # base cases 
        for j in range(len(word2)+1):
            dp[len(word1)][j] = len(word2) - j 

        for i in range(len(word1)+1):
            dp[i][len(word2)] = len(word1) - i 

        for i in range(len(word1) -1 , -1 , -1 ):
            for j in range(len(word2) -1 , -1 , -1 ):
                if word1[i] == word2[j] :
                    dp[i][j] = dp[i+1][j+1]
                else: # as it costs min among 3 , +1 cost for this cur opeeration 
                    dp[i][j] = 1 + min(dp[i+1][j] ,dp[i+1][j+1] , dp[i][j+1])
        return dp[0][0] 
        # its bottom up solving bottom most sub problemns 
        # and oming up 
        
        
        
        
        # from functools import lru_cache

# class Solution:
#     def minDistance(self, word1: str, word2: str) -> int:
#         n = len(word1)
#         m = len(word2)

#         @lru_cache(None)  # None means unbounded cache size
#         def dfs(i, j):
#             if i < 0:
#                 return j + 1
#             if j < 0:
#                 return i + 1
#             if word1[i] == word2[j]:
#                 return dfs(i - 1, j - 1)
#             return min(dfs(i - 1, j), dfs(i, j - 1), dfs(i - 1, j - 1)) + 1

#         return dfs(n - 1, m - 1)