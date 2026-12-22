class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        


        graph = defaultdict(list)

        for (x,y) , value in zip(equations , values):
            graph[x].append((y,value))
            graph[y].append((x,1/value))

        def rec(x,y , visited ):
            if x in visited:
                return -1 
            visited.add(x)
            for nei , wt in graph[x]:
                if nei == y :
                    return wt 
                val = rec(nei,y , visited)
                if val != -1 :
                    return wt * val 
            return -1 

        res = []
        for a,b in queries:
            ans = rec(a,b,set())
            print(ans)
            # ans = f"{ans:.5f}"
            res.append(ans)
        return res 

