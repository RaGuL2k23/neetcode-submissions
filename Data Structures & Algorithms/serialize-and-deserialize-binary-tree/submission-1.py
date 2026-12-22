# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        self.s = ''
        def dfs(node):
            if not node : 
                self.s+='N,'
                return 
            self.s += str(node.val)+','
            dfs(node.left)
            dfs(node.right)
        dfs(root) 
        return self.s[:-1]
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        preorder = data.split(',') 
        self.i = 0 
        def pre():
            val = preorder[self.i]
            if val == 'N':
                self.i += 1 
                return 
            
            node = TreeNode(int(val))
            self.i += 1 

            node.left = pre()
            node.right = pre()
            return node 
        return pre()