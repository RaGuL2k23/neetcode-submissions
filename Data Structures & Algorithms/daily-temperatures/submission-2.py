class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []  
        # monotonic stack (stack in decreasing order of values)
        ans = [0]*len(temperatures)
        for i , no in enumerate(temperatures):
            if not stack or no <= stack[-1][0]: # push 
                stack.append((no , i))
            else:
                # if encounterd a teperature greater than top of the 
                # pop  elements from stack untill the above condition fails 

                while stack and no >  stack[-1][0]  : 
                    val, ind  = stack.pop()
                    ans[ind] = i - ind 
                stack.append((no, i )) # add back the result to the stack 
        return ans 
                