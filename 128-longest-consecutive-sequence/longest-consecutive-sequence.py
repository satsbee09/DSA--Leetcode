class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        longest = 0

        for num in seen:
            # Check if num is a starting point
            if num-1 not in seen:
                current=num
                count=1
            # Initialize current and count
                while current+1 in seen:
                    current=current+1
                    count=count+1

            # Expand consecutive sequence
                longest=max(longest,count)
            # Update longest

        return longest