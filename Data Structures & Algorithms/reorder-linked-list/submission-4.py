# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head 
        while fast and fast.next :
            slow = slow.next
            fast = fast.next.next
        
        second_half = slow.next 
        slow.next = None 

        prev = None 
        cur = second_half
        while cur:
            nxt = cur.next
            cur.next = prev 
            prev  = cur 
            cur = nxt 
        list1 = head 
        list2 = prev 
 
        
        while list1 and list2:
            l1_nxt , l2_nxt = list1.next , list2.next 
            list1.next = list2
            list2.next = l1_nxt
            
            list1 = l1_nxt
            list2 = l2_nxt

        

        