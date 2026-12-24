class Node:
    def __init__(self , key , value):
        self.key = key
        self.value = value
        self.counter = 0
        self.next = None
        self.prev = None

class LFUCache:

    def __init__(self, capacity: int):
        self.map = {}
        self.freq = {}
        self.c = capacity

        #Nodes
        self.head = Node(-1 , -1)
        self.tail = Node(-1 , -1)

        self.head.counter = float('inf')
        
        self.head.next = self.tail
        self.tail.prev = self.head
        
    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]
            value = node.value
            self.plus(node)
            return value

        else:
            return -1

    def put(self, key: int, value: int) -> None:

        if key in self.map:
            node = self.map[key]
            node.value = value
            self.plus(node)

        else:
            if self.c <= 0:
                self.c += 1
                temp = self.tail.prev

                if self.freq.get(temp.counter) is temp:
                    del self.freq[temp.counter]

                del self.map[temp.key]
                self.remove(temp)
            
            self.c -= 1
            node = Node(key, value)
            self.ahead(self.tail, node) 

            self.plus(node)
            self.map[key] = node
    
    def plus(self, node):
        if node is self.freq.get(node.counter):
            if node.next.counter == node.counter:
                self.freq[node.counter] = node.next
            else:
                del self.freq[node.counter]

        node.counter += 1
        nodeB = self.freq.get(node.counter)

        self.freq[node.counter] = node

        if nodeB == None:
            c = node.counter - 1

            if c in self.freq:
                self.remove(node)
                nodeX = self.freq[c]
                self.ahead(nodeX , node)
        else:
            self.remove(node)
            self.ahead(nodeB, node)
    
    def swap(self, nodeA , nodeB):
        nodeA.prev.next = nodeB
        nodeB.next.prev = nodeA

        nodeB.prev = nodeA.prev

        nodeA.next = nodeB.next
        nodeB.next = nodeA

        nodeA.prev = nodeB
    
    def remove(self, node):
        prev = node.prev
        nex = node.next

        prev.next = nex
        nex.prev = prev
    
    def ahead(self, nodeA, nodeB):
        prev = nodeA.prev
        
        prev.next = nodeB
        nodeB.prev = prev
        nodeA.prev = nodeB
        nodeB.next = nodeA




# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)