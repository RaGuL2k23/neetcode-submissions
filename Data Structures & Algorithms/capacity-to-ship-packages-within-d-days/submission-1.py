class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        low  = max(weights) # atleast this much capactity needed 
        # to shift that particular weight 
        high = low * len(weights)

        res = low 
        while low <= high :
            est_capacity = (low + high) // 2 

            tot_weight = 0 
            days_count = 1 
            for w in weights:
                if tot_weight + w > est_capacity:
                    days_count += 1 
                    tot_weight = 0 

                tot_weight += w 
            if days_count <= days:
                res = est_capacity 
                high = est_capacity - 1 
            else:
                low = est_capacity + 1 
            print( est_capacity , days_count , low , high)
        return res 


