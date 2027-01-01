class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        seen=set(jewels)
        count=0;
        for char in stones:
            if(char in seen):
                count=count+1
        return count