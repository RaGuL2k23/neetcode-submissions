class Node:
    def __init__ (self ,key , val  ):
        self.key = key 
        self.val = val
        self.next = self.prev = None 

class LRUCache(object):

    def __init__(self, capacity):
        """
        :type capacity: int
        """
        self.left = Node(0,0)
        self.right = Node(0,0)

        self.cap = capacity 

        self.left.next = self.right 
        self.right.prev = self.left
        self.cache = {}

    def remove(self, node):
        prev , next =  node.prev , node.next 
        # print('remove' , node.val , node.prev  , next )
        prev.next = next
        next.prev = prev 

    def insert(self,node): # at left (most recently use)
        left_next  = self.left.next
        self.left.next = left_next.prev =  node
        node.prev = self.left
        node.next  =  left_next  
    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return self.left.next.val
        return -1 

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        node = Node(key, value)
        
        if key in self.cache:
            self.remove(self.cache[key])
            
        self.cache[key] = node 
        self.insert(node)
 
        if len(self.cache) > self.cap:
            right_prev = self.right.prev 
            self.remove(right_prev)
            del self.cache[right_prev.key] 


        
        




# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)