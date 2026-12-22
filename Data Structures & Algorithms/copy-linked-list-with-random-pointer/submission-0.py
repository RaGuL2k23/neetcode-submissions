"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
            obj = {None:None}
            cur = head 
            while cur :
                copy = Node(cur.val)
                obj[cur] = copy 
                cur = cur.next
            cur = head 
            while cur :
                copy = obj[cur] 
                copy.next = obj[cur.next]
                copy.random = obj[cur.random]
                cur = cur.next
            return obj[head]