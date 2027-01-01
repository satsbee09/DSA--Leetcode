class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        l=max(candies)
        lis=[]
        for num in  candies:
            if(extraCandies+num>=l):
                lis.append(True)
            else:
                lis.append(False)
        return lis
        