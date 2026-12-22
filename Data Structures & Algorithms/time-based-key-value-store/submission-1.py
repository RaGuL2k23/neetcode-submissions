class TimeMap:

    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in  self.map:
            self.map[key] = []
        self.map[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        if key not in  self.map:
            return res
        arr = self.map[key]
        left = 0
        right = len(arr) - 1 

        while left <= right :
            mid = (left + right) // 2 
            if arr[mid][0] <= timestamp:
                left = mid + 1 
                res = arr[mid][1]
            else:
                right = mid - 1 
        return res 
