class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        j=len(s)-1
        for i in range(len(s)):
            if s[i]==s[j-i]:
                return i
        return -1