class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ans = [] 
        for word in words:
            if self.exist(board, word):
                ans.append(word)
        return ans 
    def exist(self, board , word: str) -> bool:
        rows , cols = len(board) , len(board[0])

         # check word length can be obtained 
        if len(word) > rows*cols:
            return False
        # 2. Check Word Frequency
        board_counter = Counter()
        for row in board:
            board_counter.update(row)
        
        word_counter = Counter(word) 

        for char , count in word_counter.items():
            if board_counter[char] < count:
                return False

                
        #checking on true based condintioning 
        #i.e continue if and only if valid path is forming with mathcing word 
        def dfs(r,c , i ):
            if i == len(word):
                return True

            if (
                r < 0 or c < 0 or c >= cols or r >= rows or 
                board[r][c] != word[i] or 
                board[r][c] == '#'
             ): 
                return False

            board[r][c] = '#'

            res = (
                dfs(1+r  ,  c , i+1 ) or 
                dfs(r -1   ,  c , i+1 ) or 
                dfs(r  ,  c - 1 , i+1 ) or 
                dfs(r  ,  c + 1 , i+1 )

            )

            # it came till here mathcing with word

            board[r][c] = word[i]

            return res 

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0]:
                    if dfs(i , j , 0 ):
                        return True 
        return False 
            