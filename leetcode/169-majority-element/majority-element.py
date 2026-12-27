class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority = 0
        vote = 0
        for i in range(len(nums)):
            if vote == 0:
                majority = nums[i]
            if nums[i] == majority:
                vote += 1
            else:
                vote -= 1
        return majority
