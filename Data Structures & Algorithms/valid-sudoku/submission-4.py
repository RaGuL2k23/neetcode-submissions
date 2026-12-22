class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col  = [set() for _ in range(9)]
        row  = [set() for _ in range(9)]
        diag = defaultdict(set)
        rows , cols = 9 , 9 
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':continue 
                val = board[i][j]
                if val in diag[ (i//3,j//3) ] or val in row[i] or val in col[j]: return False
                row[i].add(val);col[j].add(val); diag[ (i//3,j//3) ].add(val)

        return True 