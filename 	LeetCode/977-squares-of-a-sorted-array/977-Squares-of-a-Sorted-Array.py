class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int ]  : 

        left =0 
        right = len(nums)-1

        res=[0]*len(nums)
    
        store = len(nums)-1

    
        while left<=right:

            left_square=nums[left]**2
            right_square=nums[right]**2

            if left_square>right_square:
                res[store]=left_square
                left+=1

            else:
                res[store]=right_square

                right-=1
            
            store -=1

        return res






            