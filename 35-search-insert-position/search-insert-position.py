class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low=0
        high=len(nums)-1
        if target>nums[len(nums)-1]:
                return len(nums)
        elif nums[0]>=target:
            return 0
        while low<high:
            mid=low+(high-low)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                high=mid-1
            elif nums[mid]<target:
                low=mid+1
        if nums[low]<target:
            return low+1
        else:
            return low