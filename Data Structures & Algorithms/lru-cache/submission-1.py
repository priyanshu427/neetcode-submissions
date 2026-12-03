# Implement the Least Recently Used (LRU) cache class LRUCache. The class should support the following operations
class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}  # key -> Node

        # Dummy boundary nodes: left = LRU end, right = MRU end
        self.left, self.right = Node(), Node()
        self.left.next = self.right
        self.right.prev = self.left

    # Remove node from its current position in the doubly linked list
    def remove(self, node: Node) -> None:
        prev, nxt = node.prev, node.next
        prev.next = nxt
        nxt.prev = prev

    # Insert node right before self.right (Most Recently Used position)
    def insert(self, node: Node) -> None:
        prev, nxt = self.right.prev, self.right
        prev.next = node
        nxt.prev = node
        node.prev = prev
        node.next = nxt

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]


# Pattern: Hash Map (key -> Node) + Doubly Linked List with Dummy Sentinels
# Time: O(1) for get and put | Space: O(capacity)
