class Solution:
    def replaceDigits(self, s: str) -> str:
        s=list(s)
        i=0
        j=1
        while i<len(s) and j<len(s):
            s[j]=chr(ord(s[i])+int(s[j]))
            i=i+2
            j=j+2
        return "".join(s)