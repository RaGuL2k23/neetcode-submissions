# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # return self.reverse(head)
        count = 0 

        cur = head 
        start = head 
        left_end = None 
        ans = None 
        while cur :
            count += 1 
            # print(count , cur.val)
            if count == k :
                nxt = cur.next
                cur.next = None 
                val = self.reverse(start)
                print(start.val , val.val )
                start.next = nxt 
                if left_end:
                    left_end.next = cur 
                left_end = start  
                start = nxt 
                count = 0

                if not ans:
                    ans = cur 
                cur = nxt 
            else:
                cur = cur.next
        return ans 
        
    def reverse(self , head:Optional[ListNode]) :
        
        cur = head 
        prev = None 
        while cur:
            nxt = cur.next 
            cur.next = prev 
            prev = cur 
            cur = nxt 
        return prev 