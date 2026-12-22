class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rowLen = len(matrix)
        colLen = len(matrix[0])
        self.prefixMat = [[0]*(colLen+1)]
        for i in range(rowLen):
            prefix = [0]
            tot = 0 
            for j in range(colLen):
                tot += matrix[i][j]
                prefix.append(tot)
            self.prefixMat.append(prefix)
        for i in range(1,rowLen+1):
            for j in range(1, colLen+1):
                self.prefixMat[i][j] += self.prefixMat[i-1][j]
        for d in self.prefixMat:
            print(d)


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return self.prefixMat[row2 + 1 ][col2 + 1 ] - self.prefixMat[row1][col2+1] \
        - self.prefixMat[row2 + 1 ][col1] + self.prefixMat[row1][col1]


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)