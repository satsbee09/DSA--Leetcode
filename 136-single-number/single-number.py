class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        c=nums[0]
        for i in range(1,len(nums)):
            c=c^nums[i]
        return c
        