class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        
        adj = defaultdict(list)

        for u,v in prerequisites:
            adj[v].append(u) 

        cache = [set() for _ in range(numCourses)]
        processed = set()
        def rec( node ): 
            if node in processed:
                return 
            for pre_req in adj[node]:

                rec(pre_req)
                # print(node,pre_req)
                cache[node].add(pre_req)
                cache[node].update(cache[pre_req])
               
            processed.add(node)
        

        ans = []

        for u , v in queries:
            rec(v)
        # for d in range(numCourses):
        #     print(d , cache[d])
        for u , v in queries:
            val =  u in cache[v]
            ans.append(val)
        return ans 