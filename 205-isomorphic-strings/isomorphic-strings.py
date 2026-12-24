class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        freq={}
        mp2 = {}
        for i in range(len(s)):
            
            if s[i] in freq and freq[s[i]]!=t[i]:
                return False
            if t[i] in mp2 and mp2[t[i]] != s[i]:
                return False
            mp2[t[i]]=s[i]
            freq[s[i]] = t[i]
        
        return True
        
