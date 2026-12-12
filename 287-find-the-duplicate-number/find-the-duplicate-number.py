class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        dup={}
        for i in nums:
            try:
                if dup[i]>0:
                    return i
            except Exception as e:
                dup[i]=1 