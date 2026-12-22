# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max = root.val
        def dfs(node):
            if not node:
                return 0 #no child , with child

            left = max(0,dfs(node.left))
            right = max( 0 ,dfs(node.right) )

            includeBoth = node.val +left + right 
            includeLeft = node.val +left 
            includeRight = node.val + right 
            self.max = max(self.max , includeBoth )
            return  max(includeLeft , includeRight)
        dfs(root)
        
        return self.max
            
            
            