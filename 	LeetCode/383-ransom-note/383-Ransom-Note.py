class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # # brute force approch
        # magazine_list=list(magazine)

        # for ch in ransomNote:
        #     if ch in magazine_list:
        #         magazine_list.remove(ch)
        #     else:
        #         return False
        # return True
        freq={}
        for ch in magazine:
            freq[ch]=freq.get(ch,0)+1
        for ch in ransomNote:
            if freq.get(ch,0)==0:
                return False
            freq[ch] -= 1
        return True