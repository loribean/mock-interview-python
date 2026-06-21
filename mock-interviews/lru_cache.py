# Mock Interview — LRU Cache
#
# Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.
#
# Implement the LRUCache class:
#
#   LRUCache(capacity: int)
#       Initializes the LRU cache with a positive capacity.
#
#   get(key: int) -> int
#       Returns the value of the key if it exists in the cache, otherwise returns -1.
#       Accessing a key counts as a "use" — it becomes the most recently used.
#
#   put(key: int, value: int) -> None
#       Updates the value of the key if it exists, or inserts the key-value pair.
#       If inserting a new key causes the cache to exceed its capacity, evict the
#       least recently used key before inserting the new one.
#
# Both get and put must run in O(1) average time complexity.
#
# Example:
#
#   cache = LRUCache(2)
#   cache.put(1, 1)       # cache: {1=1}
#   cache.put(2, 2)       # cache: {1=1, 2=2}
#   cache.get(1)          # returns 1, cache: {2=2, 1=1}  (1 is now most recent)
#   cache.put(3, 3)       # evicts key 2, cache: {1=1, 3=3}
#   cache.get(2)          # returns -1 (not found)
#   cache.put(4, 4)       # evicts key 1, cache: {3=3, 4=4}

#   cache.get(3)          # returns 3
#   cache.get(4)          # returns 4

class Node:
    def __init__(self, val, key):
        # Initialize a new node with data, previous, and next pointers
        self.val = val
        self.key = key
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity int):
        self.cache = {}
        self.capacity = capacity
        self.head = Node(0,0)
        self.tail = Node(0,0)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def get(self, key int): int
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key int, value int):
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(value, key)
        self.insert(self.cache[key])

        if self.capacity < len(self.cache):
            lru = self.head.next
            self.remove(lru)
            del self.cache[lru.key]

    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
    
    def insert(self, node):
        prev, nxt = self.tail.prev, self.tail
        prev.next = nxt.prev = node
        node.next, node.prev = nxt, prev


# --- Session Notes ---
#
# Data structure: HashMap + Doubly Linked List
#   - HashMap (key -> node) for O(1) lookup
#   - Doubly linked list for O(1) ordered eviction (head = LRU, tail = MRU)
#   - Node stores both key and val — key is needeon eviction
#
# Sentinel head/tail nodes: permanent bookmarks t
#   - Avoids null-pointer edge cases in remove() — every real node always has a prev and next
#   - Without them, removing the last node would t is None
#
# Why not an array? Moving an accessed element tohifting.
# Why doubly linked (not singly)? To splice out a node in O(1), you need node.prev.
#   With a singly linked list, you'd have to travedecessor.
#
# get() is NOT a pure read — it mutates the list
#   This means thread safety requires an exclusive lock even for reads.
#   RWLock optimization doesn't apply here withous.
#
# LFU variant: swap the linked list for frequency tracker.
#   Still O(1) — min heap would be O(log n) due to frequency updates.
#
# Python shortcut: collections.OrderedDict + move_to_end() handles this in ~10 lines.
#   Always worth mentioning in an interview, but