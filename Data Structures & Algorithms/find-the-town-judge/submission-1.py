from collections import defaultdict
class Solution:
    def findJudge(self, n: int, trustAdj: List[List[int]]) -> int:
        
        trust = defaultdict(int)

        for a , b in trustAdj:
            trust[a] -= 1 # a trusts so -1 
            trust[b] += 1 # b is being trusted 

        
        for key , val in trust.items():
            if val == n-1:
                return key 
        return -1 
