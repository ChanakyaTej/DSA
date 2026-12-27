class Solution:
    def findGCD(self, nums: list[int]) -> int:
        nums.sort()
        lo=nums[0]
        la=nums[-1]
        for i in range(lo,0,-1):
            if lo%i==0 and la%i==0:
                return i