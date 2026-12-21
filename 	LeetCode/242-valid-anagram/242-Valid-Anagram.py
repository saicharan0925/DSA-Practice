class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq ={}
        if len(s)!=len(t):
            return False
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        for ch in t:
            if freq.get(ch,0)==0:
                return False
            freq[ch]-=1
        return True

        