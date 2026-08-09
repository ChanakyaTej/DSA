from collections import defaultdict
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d=defaultdict(int)
        c=0
        c1=0
        for i in range(len(nums)):
            d[nums[i]]=1
        d=dict(sorted(d.items()))
        if not d:
            return c1
        for i,j in enumerate(d):
            if j+1 in d:
                c+=1
            elif j+1 not in d:
                c1=max(c1,c)
                c=0
        return c1+1