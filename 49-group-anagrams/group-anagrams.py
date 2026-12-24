class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq={}
        for st in strs:
           k="".join(sorted(st))
           if k not in freq:
                freq[k] = []
           freq[k].append(st)
        return list(freq.values())