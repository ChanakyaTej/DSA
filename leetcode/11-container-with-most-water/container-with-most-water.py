class Solution:
    def maxArea(self, h: List[int]) -> int:
        f=0
        l=len(h)-1
        h1=min(h[l],h[f])
        b=l-f
        a=h1*b
        while f<l:
            h1=min(h[l],h[f])
            b=l-f
            a2=h1*b
            a=max(a,a2)
            if h[f]>h[l]:
                l=l-1
            else:
                f=f+1 
        return a