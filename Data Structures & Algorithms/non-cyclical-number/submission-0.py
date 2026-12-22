class Solution:
    def isHappy(self, n: int) -> bool:
            
        def calc_sum(n):
            tot = 0 
            while n > 0:
                rem = n % 10 
                tot += rem ** 2
                n = n // 10 
            return tot 
                
        # visit = set()
        # while n != 1:
        #     if n in visit:
        #         return False
        #     visit.add(n)
        #     n = calc_sum(n)
        # return n == 1 

        # idea is 
        # for space optimization use floyds cycle det algo 
        slow , fast = n , calc_sum(n)

        while slow != fast:
            slow = calc_sum(slow)
            fast = calc_sum(fast)
            fast = calc_sum(fast)
        # if at all u both coincide 
        # the no u coincide should be 1 else 
        # cycle is formed for another no 
        return fast == 1 