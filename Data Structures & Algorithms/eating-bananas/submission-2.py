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
        res = low 
        while low <= high :
            eating_rate = (low + high) // 2 
            tot_time = 0
            for pile in piles :
                tot_time +=  math.ceil(pile/eating_rate)
            if tot_time <= h :
                res = eating_rate
                high = eating_rate - 1 
            else:
                low = eating_rate + 1 


        return res 
