class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count=0
        for num in nums:
            v=str(num)
            if(len(v)%2==0):
                count=count+1
        return count
        