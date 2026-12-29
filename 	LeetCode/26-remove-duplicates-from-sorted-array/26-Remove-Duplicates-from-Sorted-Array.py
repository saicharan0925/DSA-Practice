class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        
        unique = 1
        low = 0
        high = 1
        n=len(nums)
        while high<n:
            if nums[low]==nums[high]:
                high+=1
                continue
            else:
                low+=1
                nums[low]=nums[high]
                high+=1
                unique+=1
        return unique


 