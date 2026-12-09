class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        matrix:list[list[int]]=[]
        for i in range(rowIndex+1):
            matrix.append([1]*(i+1))
            for j in range(1,i):
                matrix[i][j]=matrix[i-1][j-1]+matrix[i-1][j]
        return matrix[rowIndex]
