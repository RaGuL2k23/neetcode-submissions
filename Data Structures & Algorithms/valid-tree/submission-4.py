class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #    a valid tree for given edges is that 
        #         - all nodes should be reachable 
        #         i.e no existing of seperate tree or node 
        #         - No cycles 
        # 
        # prev is used to keep track of the previous node which the current node has 
        # been pointed by 

        # write your code here
        if  n == 0  :
            return True 
        adj = [[] for _ in range(n)]

        for x,y in edges: # undirected graph 
            adj[x].append(y)
            adj[y].append(x)

        visit = set()

        def dfs(i , prev ):
            if i in visit:
                return False

            visit.add(i) # mark as visited 

            for nei in adj[i]:
                if nei == prev:
                    continue 
                if not dfs(nei , i ):
                    return False
            return True 
        
        # no cycle and all nodes reachable 
        return  dfs(0 , -1 ) and  len(visit) == n 