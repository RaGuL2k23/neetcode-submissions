# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        mergedLists = [] 
        while len(lists) > 1 :
            for i in range(0 , len(lists) , 2):
                l1 = lists[i]
                l2 = lists[i+1] if i+1 < len(lists) else []
                mergedLists.append(self.mergeTwoLists(l1,l2))
            lists = mergedLists
            mergedLists = []
        return lists[0]  
            
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        cur1, cur2 = list1 , list2 
        d = ListNode()
        new_node = d
        while cur1 and cur2 :
            if cur1.val < cur2.val :
                new_node.next = cur1
                cur1 = cur1.next 
            else:
                new_node.next = cur2
                cur2 = cur2.next 

            new_node = new_node.next 
        if cur1:
            new_node.next = cur1
        else:
            new_node.next = cur2 
        return d.next 