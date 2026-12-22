class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        nums = prices 
        mine = nums[0]
        tot = 0 
        for no in prices:
            mine = min(mine , no)
            tot = max(no - mine , tot)
        return tot 