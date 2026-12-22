# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:

        def isLeaf(node):
            return not(node.left or node.right)
        
        def dfs(node , parent = root):
            if not node:
                return 

            dfs(node.left , node)
            dfs(node.right, node)

            if parent and isLeaf(node) and node.val == target :
                print(node.val)
                if parent.left == node:
                    parent.left = None 
                else:
                    parent.right = None
        dfs(root)
        if root and isLeaf(root) and root.val == target:
            root = None  
        return root  
            

