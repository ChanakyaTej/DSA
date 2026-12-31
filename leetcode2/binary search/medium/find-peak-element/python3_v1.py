# Pushed: 2026-12-31 06:43:21 UTC
# Difficulty: Medium
# Runtime: 0 ms
# Memory: 19.6 MB

class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        low=0
        high=len(nums)-1
        while low<=high:
            mid=(low+high)//2
            if mid-1<0 and mid+1>=len(nums):
                return mid
            if mid==0:
                if nums[mid+1]<nums[mid]:
                    return mid
                else:
                    low=mid+1
            elif mid==len(nums)-1:
                if nums[mid-1]<nums[mid]:
                    return mid
                else:
                    high=mid-1
            else:
                if nums[mid]>nums[mid+1] and nums[mid-1]<nums[mid]:
                    return mid
                elif nums[mid+1]>nums[mid]:
                    low=mid+1
                else:
                    high=mid-1
        return mid