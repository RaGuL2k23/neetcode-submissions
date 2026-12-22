# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        cur = root
        prev = None 
        while cur :
            prev = cur 
            if val <= cur.val :
                cur = cur.left
            else:
                cur = cur.right
        if prev and val <= prev.val :
            prev.left = TreeNode(val)
        elif prev :
            prev.right = TreeNode(val)
        else:
            return TreeNode(val)
        
        return root
