class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        res = []
        for word in words:
            if self.wordSearch(word , board ):
                res.append(word)
        return res 
    def wordSearch(self , word , board ) :
        #optimization logic 
        rows , columns = len(board) , len(board[0])
        if len(word) > rows* columns: return False 
        word_counter = Counter(word) 

        board_counter = Counter()
        for row in board:
            board_counter.update(row)
        
        for k in word_counter:
            if word_counter[k] > board_counter[k]:
                return False


        #core logic 
        # true based conditioning 
        def dfs(r , c , i ):
            if i == len(word):
                return True 
            if ( r < 0 or c < 0 or r >= rows or c >= columns or  board[r][c] != word[i]  or board[r][c] == '#' ) :
                    return False 
            board[r][c] = '#'
            res = (
                dfs(r + 1 ,c   , i + 1) or 
                dfs(r -1 , c   , i + 1) or 
                dfs(r  ,   c -1, i + 1) or 
                dfs(r ,    c+1 , i + 1)
            )
            board[r][c] = word[i] # for other words to search on fresh board 
            return res 
            

        for i in range(rows):
            for j in range(columns):
                if word[0] == board[i][j]:
                    if dfs(i, j , 0  ):
                        return True 