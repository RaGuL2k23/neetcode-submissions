class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        obj = defaultdict(list)
        for course , preq in prerequisites:
            obj[course].append(preq)

        visited = set()
        def rec(course , path= set() ):
            if course in path:
                return False
            if course in visited:
                return True # skip 

            visited.add(course)
            path.add(course)
            preqs = obj[course] if course in obj else []

             
            for pre in preqs:
                if not rec(pre,path):
                    return False 
            path.remove(course)
            return True 

        for course in obj:
            if not rec(course):
                return False 

        return True 
            