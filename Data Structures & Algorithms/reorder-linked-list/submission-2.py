# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head 
        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next 
            
        second_half = slow.next 
        slow.next = None 
        first_half = head 

        # reverse 2nd half 
        prev = None 
        cur = second_half 

        while cur:
            temp = cur.next
            cur.next = prev 
            prev = cur 
            cur = temp 
        #merge 
        second_half = prev 
        
        cur1 = first_half
        cur2 = second_half
        while cur1 and cur2 :
            tmp1 , tmp2 = cur1.next , cur2.next 
            cur1.next =  cur2
            cur2.next = tmp1 

            cur1 = tmp1 
            cur2 = tmp2 
            


