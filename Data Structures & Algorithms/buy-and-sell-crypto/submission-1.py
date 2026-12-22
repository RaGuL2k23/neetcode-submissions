class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mine = prices[0]
        mx = 0
        for p in prices :
            mine = min(mine , p )
            mx = max(mx , p - mine )

        return mx 