class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []  
        # monotonic stack (stack in decreasing order of values)
        stack = [] 
        n  = len(temperatures) 
        res = [0] *n 
        for i in range(n):
            no = temperatures[i]
            while stack and  no > temperatures[stack[-1]]:

                idx = stack.pop()
                res[idx] = ( i - idx  )

            stack.append(i)
        return res  
