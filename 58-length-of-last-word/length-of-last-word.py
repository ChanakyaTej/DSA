class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        w=s.split()
        w=w[len(w)-1]
        return len(w)