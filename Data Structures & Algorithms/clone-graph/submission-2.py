"""
import copy
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node :
            return  
        obj = {}
        def rec(node,copyNode):          
            if node in obj:
                return 
            obj[node] = copyNode
            for nei in node.neighbors: 
                                    
                neiCpy = obj[nei] if nei in obj else Node(nei.val) 
                copyNode.neighbors.append( neiCpy )
                rec(nei,neiCpy)
            return copyNode
        copyNode = Node(node.val) 
        rec(node,copyNode)
        return copyNode

