class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        su=0
        for i in range(len(arr)):
            su=su+arr[i]
        ss=0
        if su%3==0:
           ss=su//3
        else:
            return False
        si=0
        sj=0
        for i in range(len(arr)):
            si=si+arr[i]
            if si==ss:
                si=0
                sj=sj+1
            else:
                continue 
        if sj>=3:
            return True
        else:
            return False 