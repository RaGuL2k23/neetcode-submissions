# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        isSame = [ True ]
        def dfs(node1 , node2  ):
            if (not node1 and node2) or (not node2 and node1):
                 isSame[0] = False
                 return 
            if not node1 or not node2 : return 
            if node1.val != node2.val : isSame[0] = False
            dfs(node1.left , node2.left)
            dfs(node1.right , node2.right)
        dfs(p,q)
        return isSame[0]



            