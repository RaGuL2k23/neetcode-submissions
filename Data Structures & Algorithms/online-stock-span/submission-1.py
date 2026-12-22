class StockSpanner:

    def __init__(self):
        self.arr =[]
        self.i = 0
        self.st = []
    def next(self, price: int) -> int:
        idx = self.i
        val = 1 
        while self.st and price >= self.arr[self.st[-1]] :
            self.st.pop()
            val = idx - (self.st[-1] if self.st else -1 )

        
        self.st.append(idx)
        self.arr.append(price)
        self.i += 1 
        
        return val 


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)