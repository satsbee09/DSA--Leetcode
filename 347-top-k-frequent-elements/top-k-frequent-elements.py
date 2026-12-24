class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        ans=[]
        for num in nums:
            freq[num]=freq.get(num,0)+1

        for i in range(k):
            num=max(freq,key=freq.get)
            ans.append(num)
            del freq[num]
        return ans
        