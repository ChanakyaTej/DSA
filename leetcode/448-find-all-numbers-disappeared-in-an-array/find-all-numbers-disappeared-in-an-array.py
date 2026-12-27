class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        not_present=[]
        numbers={}
        for i in range(len(nums)):
            numbers[nums[i]]=i
        for i in range(1,len(nums)+1):
            try:
                if numbers.pop(i)>=0:
                    continue
            except Exception as e:
                not_present.append(i)
        return not_present