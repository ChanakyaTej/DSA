class Solution:
    def isPalindrome(self, x: int) -> bool:
        x=list(str(x))
        first=0
        last=len(x)-1
        while first<last:
            if x[first]==x[last]:
                first=first+1
                last=last-1
            else:
                return False
        return True 