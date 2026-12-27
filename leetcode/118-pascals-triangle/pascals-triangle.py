class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        matrix:list[list[int]]=[]
        for i in range(numRows):
            matrix.append([1]*(i+1))
            for j in range(1,i):
                matrix[i][j]=matrix[i - 1][j - 1] + matrix[i - 1][j]
        return matrix