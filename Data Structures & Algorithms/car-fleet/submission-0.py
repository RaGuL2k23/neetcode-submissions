class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # calculate time for each to reach and if collides 
        # then the speed is going to be the one at starting 
        # so sort and reverse 
        # traverse from sorted reverse and see whcih collides 

        pairs = [(position[i] , speed[i] ) for i in range(len(position)) ]
        pairs.sort(reverse  = True )
        curFleet = stack = []
        for pos , speed in pairs:
            distanceToReachDest = float(target - pos) / speed
            stack.append(distanceToReachDest)
            if len(stack) >= 2 and stack[-1] <= stack[-2]: 
                stack.pop()
        return len(stack)
            
            
            
            
            # if curFleet < distanceToReachDest: # if current car is slow than previous car it cant catch it and join a fleet 
            # # i.e fleet count increases 
        #         fleet += 1 
        #         curFleet = distanceToReachDest
        # return fleet 