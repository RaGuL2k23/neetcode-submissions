class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preq = defaultdict(set)
        done = set() # instead of setting to [] indicating no preq
        for x,y in prerequisites:
            preq[x].add(y)  # preq x is y 
        
        visit = set()

        def dfs(crs):
            if crs in visit:  # if more than one visit cycle is formed
                return False
            if crs in done :
            # if preq[crs] == [] : # no pres for this course 
                return True # then true 
            visit.add(crs)
            for prerequisite in preq[crs]:
                if not dfs(prerequisite ):return False
            visit.remove(crs)
            # preq[crs] = []
            done.add(crs)
            return True
        
        for crs in range(numCourses):
            if not dfs(crs): return False
        return True 
        
        
        