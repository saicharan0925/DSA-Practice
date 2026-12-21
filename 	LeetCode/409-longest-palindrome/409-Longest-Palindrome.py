class Solution:
    def longestPalindrome(self, s: str) -> int:

        # #brute froce
        # length = 0
        # middle_used = False

        # for ch in set(s):
        #     count= s.count(ch)
        #     if count%2==0:
        #         length+=count
        #     else:
        #         length+=count - 1
        #         if not middle_used:
        #             length +=1
        #             middle_used=True
        # return length

        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch,0)+1
        
        length = 0
        middle_used = False

        for count in freq.values():
            length +=count - (count%2)

            if count%2==1:
                middle_used = True

        if middle_used:
            length += 1
        
        return length