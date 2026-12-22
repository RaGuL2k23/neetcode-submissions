class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        low = (sum(piles)//h)
        low = max(1, low)
        high = max(piles)  

        #[1,2,3,4,5]
        res = high
        while low <= high :
            midRate = (low + high ) // 2 
            # print(midRate)
            total = 0 
            for no in piles:
                total += math.ceil(no / midRate) 

            if total <= h :
                res = midRate 
                high =midRate -1 
            else:
                low =  midRate+1 
        return res 

