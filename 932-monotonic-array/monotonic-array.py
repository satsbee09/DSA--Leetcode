class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        incre=True
        for i in range(len(nums)-1):
            if(nums[i]<=nums[i+1]):
                continue
            else:
                incre=False

        dec=True
        for i in range(len(nums)-1):
            if(nums[i]>=nums[i+1]):
                continue
            else:
                dec=False
        return incre or dec
