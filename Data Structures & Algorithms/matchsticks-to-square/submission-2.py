class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        

        n = len(matchsticks)
        tot = sum(matchsticks)
        if tot % 4 != 0 or n < 4 :
            return False 
        matchsticks.sort(reverse=True)
        target = tot // 4 
        side = [0]*4 
        def rec(i):
            if i == n :
                return True 
            seen = set()
            for j in range(4):
                if side[j] in seen :
                    continue
                seen.add(side[j]) # skip adding same matchstick in next side , as sides are all same anyways irrespective of direction 
                if side[j] + matchsticks[i] <= target:
                    side[j] += matchsticks[i]
                    if rec(i+1):
                        # print(side)
                        return True 
                    side[j] -= matchsticks[i]
                elif side[j] == 0 :
                    break 
            return False 
        
        return rec(0)



            

