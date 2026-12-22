class ListNode :
    def __init__(self , key , next = None  ) -> None:
        self.key  = key 
        self.next = next

class MyHashSet:

    def __init__(self):
        self.bucketSize = 789
        self.buckets = [ListNode(-1) for _ in range(self.bucketSize)]
    def _get_hash(self , key ):
        return key % self.bucketSize

    def add(self, key: int) -> None:
        idx = self._get_hash(key)
        curr = self.buckets[idx]
        while curr.next:
            if curr.next.key == key :
                return 
            curr = curr.next
        curr.next = ListNode(key)
        


    def remove(self, key: int) -> None:
        idx = self._get_hash(key)
        curr = self.buckets[idx]

        while curr.next:
            if curr.next.key == key :
                curr.next = curr.next.next
                return 
            curr = curr.next       

    def contains(self, key: int) -> bool:
        idx = self._get_hash(key)
        curr = self.buckets[idx]
        
        while curr.next:
            if curr.next.key == key:
                return True 
            curr = curr.next
        return False 

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)