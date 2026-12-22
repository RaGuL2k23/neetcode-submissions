class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []  
        # monotonic stack (stack in decreasing order of values)
        n =  len(temperatures)
        res = [0] * n 

        for i , temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                idx = stack.pop()
                val = i - idx 
                res[idx] = val 

            stack.append(i)
        return res 
