class MyQueue:

    def __init__(self):
        self.arr1 = []
        self.arr2 = []

    def push(self, x: int) -> None:
        self.arr1.append(x)

    def pop(self) -> int:
        while len( self.arr1 ) > 1 :
            self.arr2.append(self.arr1.pop())
        ans = self.arr1.pop()
        self.arr2.reverse()
        self.arr1 , self.arr2 = self.arr2 , self.arr1
        return ans 

    def peek(self) -> int:
        return self.arr1[0]

    def empty(self) -> bool:
        return len(self.arr1) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()