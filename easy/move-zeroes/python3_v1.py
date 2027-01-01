# Pushed: 2027-01-01 06:21:34 UTC
# Difficulty: Easy
# Runtime: 2 ms
# Memory: 21 MB

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        slow=0
        for i in range(len(nums)):
            if nums[i]!=0:
                nums[slow],nums[i]=nums[i],nums[slow]
                slow=slow+1
        return nums 