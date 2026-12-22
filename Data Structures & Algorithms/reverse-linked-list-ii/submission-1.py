# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        cur = head 
        prevLeft = None
        for _ in range(left-1):
            prevLeft = cur
            cur = cur.next
        start = cur 
        print(start.val)

        for _ in range(left,right):
            cur = cur.next
        
        end = cur 
        print(end.val)
        remaining = cur.next
        end.next = None 

        prev = remaining 
        start_node = start 
        while start_node :
            next_node = start_node.next
            start_node.next = prev 
            prev = start_node
        
            start_node = next_node
        # print(start.next  , end.val)
        if prevLeft:
            prevLeft.next = end 
            return head 
        else:
            return end 
