class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # idea is 
        # if any index i consists even one value out of 3 > (gt) target 
        # then it should be omitted 
        res = set()
        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2] :
                continue 
            for i , v in enumerate(t): # store target's matching index 
                if v == target[i]:
                    res.add(i)
                if len(res) == 3:
                    return True 
        return len(res) == 3     # should matched all 3 indicies of target 