class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max_wealth=0
        for customers in accounts:
            wealth=sum(customers) 
            if wealth>max_wealth:
               max_wealth=wealth
        return max_wealth