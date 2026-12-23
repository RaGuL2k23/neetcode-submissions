class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        obj = defaultdict(list)
        
        for x,y in prerequisites:
            obj[x].append(y)

        print(obj)
        visited = set()
        mainVisited = set()
        def rec(node ):
            if node in visited:
                return False
            if node in mainVisited:
                return True 
            
            visited.add(node)
            mainVisited.add(node)

            for preReq in obj[node]: 
                if not rec(preReq):
                    return False 
            visited.remove(node)
            return True 
        
        for i in range(numCourses):
            if i in mainVisited: 
                print("skip" , i)
                continue
            if not rec(i):
                return False 
        return True 

