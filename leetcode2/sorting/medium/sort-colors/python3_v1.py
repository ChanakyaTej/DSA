# Pushed: 2026-12-31 06:18:29 UTC
# Difficulty: Medium
# Runtime: 0 ms
# Memory: 19.6 MB

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        z=0
        o=0
        t=0
        for i in range(len(nums)):
            if nums[i]==0:
                z=z+1
            elif nums[i]==1:
                o=o+1
            else:
                t=t+1
        nums[:]=[0]*z+[1]*o+[2]*t
        return nums