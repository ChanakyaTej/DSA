# Pushed: 2026-12-30 12:41:12 UTC
# Difficulty: Unknown
# Runtime: 0 ms
# Memory: 20.8 MB

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        low=0
        high=len(nums)-1
        a=-1
        b=-1
        while low<=high:
            mid=(low+high)//2
            if nums[mid]==target:
                if mid==0:
                     a=mid
                     break
                elif nums[mid-1]<nums[mid]:
                     a=mid
                     break
                else:
                    high=mid-1
            elif nums[mid]>target:
                high=mid-1
            else:
                low=mid+1
        start=0
        end=len(nums)-1
        while start<=end:
            midd=(start+end)//2
            if nums[midd]==target:
                if midd==len(nums)-1:
                    b=midd
                    break
                elif nums[midd+1]>nums[midd]:
                    b=midd
                    break
                else:
                    start=midd+1
            elif nums[midd]>target:
                end=midd-1
            else:
                start=midd+1
        return [a,b]