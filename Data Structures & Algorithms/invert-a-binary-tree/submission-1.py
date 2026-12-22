# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        def dfs(node):
            if not node:
                return 
            dfs(node.left)
            dfs(node.right)
            left = right = None 
            if node.left:
                left = node.left
            if node.right:
                right = node.right
            node.left , node.right = right , left 
            return node 
        return dfs(root)

            
            