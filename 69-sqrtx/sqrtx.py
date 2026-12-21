class Solution:
    def mySqrt(self, x: int) -> int:
        low=0
        high=x
        m=0
        if x<2:
            return x
        while low<=high:
            mid=low+(high-low)//2
            sq=mid*mid
            if sq==x:
                return mid
            elif sq>x:
                high=mid-1
            elif sq<x:
                low=mid+1
        return low+(high-low)//2