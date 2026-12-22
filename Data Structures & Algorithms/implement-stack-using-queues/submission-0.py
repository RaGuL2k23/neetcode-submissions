from collections import deque

class MyStack:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        self.q1.append(x)

    def pop(self) -> int:
        while len(self.q1) > 1:
            self.q2.append(self.q1.popleft())

        ans = self.q1.popleft()

        self.q1, self.q2 = self.q2, self.q1
        return ans

    def top(self) -> int:
        ans = self.pop()
        self.push(ans)
        return ans

    def empty(self) -> bool:
        return len(self.q1) == 0


