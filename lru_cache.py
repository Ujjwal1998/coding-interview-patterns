from collections import deque


class DLLNode:
    def __init__(self, key, val):
        self.next = None
        self.prev = None
        self.key = key
        self.val = val


class LRUCache:
    def __init__(self, capacity):
        self.size = 0
        self.head = DLLNode(0, 0)
        self.tail = DLLNode(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.map = {}
        self.capacity = capacity

    def get(self, key):
        if key in self.map:
            node = self.map[key]
            node.prev.next = node.next
            node.next.prev = node.prev
            self.head.next.prev = node
            node.prev = self.head
            node.next = self.head.next
            self.head.next = node
            return node.val
        else:
            return None

    def put(self, key, val):
        if key in self.map:
            self.get(key)
            self.map[key].val = val
            return
        if self.size == self.capacity:
            del self.map[self.tail.prev.key]
            self.tail.prev.prev.next = self.tail
            self.tail.prev.next = None
            self.tail.prev = self.tail.prev.prev
            self.tail.prev.prev = None
        else:
            self.size += 1
        new_node = DLLNode(key, val)
        self.head.next.prev = new_node
        new_node.next = self.head.next
        new_node.prev = self.head
        self.head.next = new_node
        self.map[key] = new_node


lru = LRUCache(2)
lru.put(1, 1)
lru.put(2, 2)
print(lru.get(1))
lru.put(3, 3)
print(lru.get(2))
lru.put(4, 4)
print(lru.get(1))
print(lru.get(3))
print(lru.get(4))
