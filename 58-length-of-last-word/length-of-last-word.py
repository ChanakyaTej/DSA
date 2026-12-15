class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.rstrip()
        i=len(s)-1
        c=0
        while i>=0:
            if s[i]==" ":
                break
            else:
                c=c+1
            i=i-1
        return c