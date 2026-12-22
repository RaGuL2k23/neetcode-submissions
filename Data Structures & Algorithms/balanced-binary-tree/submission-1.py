# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:return  [True , 0 ]
            
            l = dfs(node.left)
            r = dfs(node.right)
            # if prev result is false u should carry those 
            balanced = l[0] and r[0] and  not abs(l[1]-r[1]) > 1 
            # print(node.val , balanced , l , r )
            return [ balanced ,1 + max(l[1] ,r[1])]
        ans = dfs(root) 

        return ans[0]
            

