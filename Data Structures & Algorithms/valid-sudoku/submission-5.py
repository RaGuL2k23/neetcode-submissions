class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = 9 
        row = [set() for _ in range(n)]
        col = [set() for _ in range(n)]
        dig = defaultdict(set)

        for i in range(n):
            for j in range(n):
                no = board[i][j]
                if no == '.':
                    continue
                if no in row[i] or no in col[j] or no in dig[(i//3 , j//3)]:
                    return False
                row[i].add(no)
                col[j].add(no)
                dig[(i//3 , j//3)].add(no)
        return True


        