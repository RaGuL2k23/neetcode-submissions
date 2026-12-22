# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        car = 0 
        dum = ListNode()
        cur = dum 
        while l1 or l2 or car == 1 :
            v1 = v2 = 0 
            if l1:
                v1 = l1.val 
                l1 = l1.next
            if l2:
                v2 = l2.val 
                l2 = l2.next
            
            tot = v1 + v2 + car 
            val = tot % 10
            if tot >= 10 :
                car = 1 
            else:
                car = 0
            node = ListNode(val)
            cur.next = node 
            cur = cur.next
        return dum.next
            

