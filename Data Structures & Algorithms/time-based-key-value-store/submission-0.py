class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = list()
        self.store[key].append( (value , timestamp) )

    def get(self, key: str, timestamp: int) -> str:
        res = ''
        arr = self.store.get(key , [])
        l = 0 
        r = len(arr) -1 
        while l <= r :
            m = mid = (l+r) //2 
            if timestamp == arr[m][1]:
                return arr[m][0]
            elif arr[m][1] <= timestamp :
                res =  arr[m][0] # most recent can be less than timestamp but (closest) not grtr
                l = mid + 1 
            else:
                r = mid -  1
        return res 
        
        return res 
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)