class Solution:
    def findGCD(self, nums: list[int]) -> int:
        nums.sort()
        lo=nums[0]
        la=nums[len(nums)-1]
        gcd=1
        for i in range(1,la+1):
            if lo%i==0 and la%i==0:
                gcd=i
        return gcd