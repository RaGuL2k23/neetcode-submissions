class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0 :
            return False 
        count = Counter(hand)
        
        minH = list(count.keys())
        heapq.heapify(minH) 
        while minH:
            first  = mini = minH[0] 
            for i in range(first , first + groupSize):
                if i not in count:
                    return False
                count[i] -= 1 
                if count[i] == 0 :
                    if i != minH[0] : # cause the element to exhaust 1st should be minimum of all otherwise it refers to a missing value  
                        return False
                    heapq.heappop(minH)
        return True 