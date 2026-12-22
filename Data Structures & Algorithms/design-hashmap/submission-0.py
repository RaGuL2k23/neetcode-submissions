class ListNode:
    def __init__(self , key ,value = -1 , next =None ) -> None:
        self.key = key 
        self.value = value 
        self.next = next 
        
class MyHashMap:

    def __init__(self):
        self.bucketSize = 858
        self.buckets = [ListNode(-1) for _ in range(self.bucketSize)]        

    def _get_hash(self , key ):
        return key % self.bucketSize

    def put(self, key: int, value: int) -> None:    
        idx = self._get_hash(key)        
        curr = self.buckets[idx]

        while curr.next:
            if curr.next.key == key:
                curr.next.value = value
                return 
            curr = curr.next
        curr.next = ListNode(key , value)



    def get(self, key: int) -> int:
        idx = self._get_hash(key)        
        curr = self.buckets[idx]

        while curr.next:
            if curr.next.key == key:
                return curr.next.value;
            curr = curr.next
        return -1 
        

    def remove(self, key: int) -> None:
        idx = self._get_hash(key)        
        curr = self.buckets[idx]

        while curr.next:
            if curr.next.key == key:
                
                curr.next = curr.next.next
                # print(curr.next.key)
                return 
            curr = curr.next
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)