class Solution:
    def firstUniqChar(self, s: str) -> int:
        d={}
        for i in range(len(s)):
            try: 
                d[s[i]]=[d[s[i]][0]+1,i]
            except Exception as e:
                d[s[i]]=[1,i]
        for i in d:
            if d[i][0]==1:
                return d[i][1]
        return -1