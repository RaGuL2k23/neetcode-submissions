class MinStack:

    def __init__(self):
        self.stack = [] 
        self.min_arr = []

    def push(self, val: int) -> None:
        self.stack.append(val)        
        self.min_arr.append( min( val , self.min_arr[-1] ) if self.min_arr else val )

    def pop(self) -> None:
        self.stack.pop()
        self.min_arr.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_arr[-1]
