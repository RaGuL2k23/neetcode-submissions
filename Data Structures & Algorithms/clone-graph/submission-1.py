"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        obj = {}

        def dfs(node):
            if node in obj :
                return obj[node]
            
            obj[node] = copy = Node(node.val) #create a copy in obj for node
            for nei in node.neighbors:
                obj[node].neighbors.append(dfs(nei)) # append its neighbors mean time visiting 
                        # it and appending their neighbors  recursive untill explore all and in obj 
            return obj[node]
        return dfs(node)

        # q = deque([node])
        # obj[node] = Node(node.val)
        # while q :
        #     cur = q.popleft()
        #     for nei in cur.neighbors:
        #         if nei not in obj:
        #             obj[nei] = Node(nei.val)
        #             q.append(nei)
        #         obj[cur].neighbors.append(obj[nei])
        # return obj[node]
            