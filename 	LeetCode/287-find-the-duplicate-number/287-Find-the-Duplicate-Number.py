class Solution:
    def findDuplicate(self, nums: list[int]) -> int:

# floyds approch
        # slow = nums[0]
        # fast = nums[0]

        # while True:
        #     slow = nums[slow]
        #     fast = nums[nums[fast]]

        #     if slow == fast :
        #         break
        # slow = nums[0]
        # while slow != fast:
        #     slow = nums[slow]
        #     fast = nums[fast]
        # return slow


            seen =set()
            for i in nums:
                if i in seen:
                    return i
                seen.add(i)
            return -1
