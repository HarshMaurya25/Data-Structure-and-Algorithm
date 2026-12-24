class Node:
    def __init__(self , key , value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.head = Node(-1 , -1)
        self.tail = Node(-1, -1)
        self.c = capacity
        self.head.next = self.tail
        self.tail.prev = self.head

        self.map = {}

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]

            node.prev.next = node.next
            node.next.prev = node.prev

            node.next = self.head.next
            node.prev = self.head
            self.head.next.prev = node
            self.head.next = node

            return node.value

            return self.map[key].value
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]

            node.prev.next = node.next
            node.next.prev = node.prev

            node.next = self.head.next
            node.prev = self.head
            self.head.next.prev = node
            self.head.next = node

            node.value = value

        else:
            if self.c == 0:
                x = self.tail.prev
                x.prev.next = self.tail
                self.tail.prev = x.prev
                self.c += 1

                del self.map[x.key]
            
            self.c -= 1
            node = Node(key , value)
            node.next = self.head.next
            node.prev = self.head        
            self.head.next.prev = node
            self.head.next = node 

            self.map[key] = node


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)