# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dum = ListNode()

        curr = dum 
        while list1 or list2:
            l1_val , l2_val = 10000 , 10000
            if  list1:
                l1_val = list1.val
            if list2:
                l2_val = list2.val
            
            
            if list1 and l1_val < l2_val:
                curr.next = ListNode(l1_val)
                list1 =list1.next
            elif list2 :
                curr.next = ListNode(l2_val)
                list2 =list2.next
            curr = curr.next
            print(curr.val)
        return dum.next


        