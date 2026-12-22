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
        h_map = {}
        h_map[None] = None 

        cur = head 
        dum = Node(0)
        new = dum 

        while cur:
            new_node = Node(cur.val)
            h_map[cur] = new_node
            cur = cur.next
            new.next = new_node
            new = new.next
        
        cur = head 

        while cur :
            nxt = h_map[cur.next]
            rand = h_map[cur.random]
            new_node = h_map[cur]

            new_node.next = nxt 
            new_node.random = rand 

            cur = cur.next
        return dum.next
        

        # while cur :
        #     new_node = Node(cur.val)
        #     new_next = new_rand = None 
        #     if cur.next:
        #         new_next = Node(cur.next.val)
        #     if cur.random:
        #         new_rand = Node(cur.next.random)