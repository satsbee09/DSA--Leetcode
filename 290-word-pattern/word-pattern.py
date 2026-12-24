class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words=s.split()
        freq1={}
        freq2={}
        if len(words)!=len(pattern):
            return False
        for ch, word in zip(pattern,words) :
            if ch in freq1 and freq1[ch]!=word:
                return False
            if word in freq2 and freq2[word]!=ch:
                return False
            freq1[ch]=word
            freq2[word]=ch
        return True


                        