class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # calculate time for each to reach and if collides 
        # then the speed is going to be the one at starting 
        # so sort and reverse 
        # traverse from sorted reverse and see whcih collides 

        n = len(speed)
        cars = [[position[i] , speed[i]] for i in range(n)]
        cars.sort(key  = lambda x : x[0] , reverse=True)
        fleets = 0 
        prevTime = 0 
        for car_pos , car_speed in cars:
            distance = target - car_pos
            time = distance/car_speed
            if time > prevTime:
                fleets += 1 
                prevTime = time
            

        print(cars)
        return fleets

