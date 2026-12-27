class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        result=[]
        cs=0
        rs=0
        re=len(matrix)-1
        ce=len(matrix[0])-1
        while cs<=ce and rs<=re:
            for i in range(cs,ce+1):
                result.append(matrix[rs][i])
            rs=rs+1
            for j in range(rs,re+1):
                result.append(matrix[j][ce])
            ce=ce-1
            if rs<=re:
                for k in range(ce,cs-1,-1):
                    result.append(matrix[re][k])
                re=re-1
            if cs<=ce:
                for f in range(re,rs-1,-1):
                    result.append(matrix[f][cs])
                cs=cs+1
        return result 