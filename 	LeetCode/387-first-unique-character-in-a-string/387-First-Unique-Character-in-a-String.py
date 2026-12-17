class Solution:
    def firstUniqChar(self, s: str) -> int:
        # # brute force appoch
        # for i in range(len(s)):
        #     count = s.count(s[i])
        #     if count == 1:
        #         return i

        
        # return -1

        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        for i in range(len(s)):
            if freq[s[i]] == 1:
                return i
        return -1
