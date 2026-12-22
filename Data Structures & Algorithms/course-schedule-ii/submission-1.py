class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        for x, y in prerequisites:
            adj[x].append(y)

        cycle = set()
        done = set()
        output = [] # store ans 
        def dfs(crs):
            if crs in cycle:
                return False 
            if crs in done :
                return True 

            cycle.add(crs)
            
            for pre in adj[crs]:
                if not dfs(pre): return False
            cycle.remove(crs)
            output.append(crs)
            done.add(crs)
            return True 
        for crs in range(numCourses): # because there may be different preq for dif crs so 
                            # check for all courses if its possible to finish 
                            # done set will optimise
            if not dfs(crs): return []
        return output