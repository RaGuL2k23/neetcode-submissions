class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        tot = 0 

        buy = None 
        n  = len(prices)

        for i,no in enumerate(prices):
            if  buy is None or no < buy :
                buy = no 
            
            elif no > buy :
                if i + 1 < n and prices[i+1] > no :
                    print("d", buy , no , tot )
                    pass 
                else:
                    tot += no - buy 
                    buy = None 
            print(buy , no , tot)
        return tot 


