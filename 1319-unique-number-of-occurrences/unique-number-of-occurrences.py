class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq={}
        for num in arr:
            freq[num]=freq.get(num,0)+1
        seen=set()
        for mp in freq.values():
            if mp in seen:
                return False
            seen.add(mp)
        
        return True
        