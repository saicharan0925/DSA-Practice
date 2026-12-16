
class Solution:
    def twoSum(self, nums, target):
        seen = {}

#    #brute force approch
#        """ for i in range(len(nums)):
#             for j in  range(i+1,len(nums)):
#                 if nums[i] + nums[j] == target:
#                      return [i,j]"""

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement],i]
            seen[num]=i