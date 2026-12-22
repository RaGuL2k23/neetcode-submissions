class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # if u eat at max(piles) rate value atmost
        # it is guarenteed u will find a value as len(piles) <= h 
        # ex [1,2,3] if k = 3 u can eat all at h = 3  , h can be any 
        # so if h is greater u can eat even slower value of k (atleaast 1 ) to atmost max(piles) in order to finish all piles 

        # u cant use remaining time foto eat other pile so only len(piles) <= h 

        low = math.ceil(sum(piles)/h) # why not 0 ? because it should be the minimum 
            # value possible as it is the efficient yet not correct answer 
            # just for optimization 
        high = max(piles)
        res = high
        while low <=  high :
            k = (low+high) // 2 

            hours = 0 
            for no in piles:
                hours += math.ceil(no/k)
            
             
            if  hours <= h :
                res = min(res , k )
                high = k - 1
            else:
                low = k + 1 
        return res 



