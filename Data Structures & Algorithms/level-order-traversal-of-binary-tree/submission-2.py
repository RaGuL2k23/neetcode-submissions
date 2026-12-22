# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque([root])
        res = [] 
        while q :
            arr = []
            for _ in range(len(q)):
                node = q.popleft()
                if not node:
                    continue
                arr.append(node.val)
                left , right = node.left , node.right
                q.append(left)
                q.append(right)
            if len(arr) > 0 :
                res.append(arr)
        return res 

        