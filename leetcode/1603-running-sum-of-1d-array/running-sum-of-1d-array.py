class Solution(object):
    def runningSum(self, nums):
        sum=[]
        for i in range(len(nums)):
            if i==0:
                sum.append(nums[0])
            else:
                sum.append(sum[i-1]+nums[i])
        
        return sum  