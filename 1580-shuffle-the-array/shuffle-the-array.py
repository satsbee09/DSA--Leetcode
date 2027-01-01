class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        lis=[]
        for i in range(n):
            lis.append(nums[i])
            lis.append(nums[i+n])
        
        return lis