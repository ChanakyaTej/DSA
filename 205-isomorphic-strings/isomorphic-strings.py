class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s=list(s)
        d={}
        if len(s)==len(t):
            for i in range(len(s)):
                if s[i] not in d and t[i] not in d.values():
                    d[s[i]]=t[i]
                else:
                    continue
            try:
                for i in range(len(s)):
                    s[i]=d[s[i]]
            except Exception as e:
                return False
            if "".join(s)==t:
                return True
            else:
                return False 
        else:
            return False