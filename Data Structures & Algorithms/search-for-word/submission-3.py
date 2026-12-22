class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row = len(board)
        col = len(board[0])
        # check word length can be obtained 
        if len(word) > row*col:
            return False
        # 2. Check Word Frequency
        board_counts = Counter()
        word_counts = Counter(word)
        for row_vals in board:
            board_counts.update(row_vals)

        for char, count in word_counts.items():
            if board_counts[char] < count:
                return False

        # row = len(board)  
        # col = len(board[0])

        path = set() 
        def dfs (r , c ,i ):
            if i == len(word):
                return True

            if (
                 r > row-1 or c >= col or r<0 or c < 0 
                or board[r][c] != word[i] or
                # (r,c) in path 
                board[r][c] == '#'
             ):
                return False
            board[r][c] = '#'
            # path.add((r,c))

            res = (dfs(r,c+1 ,i+1) or 
                dfs(r,c-1 , i+1) or 
                dfs(r-1,c , i+1) or 
                dfs(1+r,c , i+1) 
                    )

            # path.remove((r,c))
            board[r][c] = word[i]

            return res 

        for i in range(row):
            for j in range(col):
                if dfs(i,j,0):
                    return True 
        return False 
