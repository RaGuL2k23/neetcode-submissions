class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        

        obj = defaultdict(list)
        for course , preq in prerequisites:
            obj[course].append(preq)

        visited = set()
        order = []
        def rec(course , path= set()   ):
            if course in path:
                return False
            if course in visited:
                return True # skip 

            visited.add(course)
            path.add(course)
            preqs = obj[course] if course in obj else []

             
            for pre in preqs:
                if not rec(pre,path ):
                    return False 
            path.remove(course)
            order.append(course)
            return True 

        
        for course in range(numCourses): 
            if not rec(course):
                return [] 

        return order 
            