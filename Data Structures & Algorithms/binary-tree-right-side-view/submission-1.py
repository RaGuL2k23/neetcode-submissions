# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque([root])
        res = []
        while q :
            arr = []
            for _ in range(len(q)):
                node = q.popleft()
                if not node:
                    continue 
                q.append(node.left)
                q.append(node.right)
                arr.append(node.val)
            if len(arr) > 0 :
                res.append(arr[-1])
        return res 

