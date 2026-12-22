# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        q = deque([root])
        st = ""
        while q:
            for _ in range(len(q)):
                node = q.popleft()
                if not node:
                    st+='N#'
                    continue 
                st += str(node.val) + "#"
                q.append(node.left)
                q.append(node.right)
        return st 
                

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        print(data)
        arr = data.split('#') ; arr.pop() 
        if arr[0] == 'N':
            return    
        arr.reverse()
        root = TreeNode(arr.pop())     
        q = deque([root])
        while q :
            for _ in range(len(q)):
                node = q.popleft()
                left = arr.pop()
                right = arr.pop()
                if left != 'N':
                    node.left = TreeNode(int(left))
                    q.append(node.left)
                if right != 'N':
                    node.right = TreeNode(int(right))
                    q.append(node.right)
                

        return   root

