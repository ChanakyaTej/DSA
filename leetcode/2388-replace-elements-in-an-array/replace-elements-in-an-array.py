class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = {}
        for i in range(len(nums)):
            n[nums[i]] = i

        for x, y in operations:
            idx = n.pop(x)
            nums[idx] = y
            n[y] = idx
        return nums