# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow , fast =  head , head.next 
        # find mid 
        while fast and fast.next : 
            fast = fast.next.next
            slow = slow.next 
        second_half = slow.next
        slow.next = prev = None 
 
        while second_half:
            temp = second_half.next 
            second_half.next = prev 
            prev = second_half
            second_half = temp 
        
        first , second = head , prev 
        while second :
            first_next , second_next = first.next , second.next 

            first.next = second 
            second.next = first_next 

            first = first_next 
            second = second_next 
