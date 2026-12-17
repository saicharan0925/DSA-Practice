class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = {}
        for num in nums:
            freq[num]=freq.get(num,0)+1

        for num in freq:
            if freq[num]>len(nums)//2:
                return num
        # brute forcce
    #    """ for num in nums:
    #         count=nums.count(num)
    #         if count>len(nums)//2:
    #             return num"""