# Q13: Consistent Hashing
import hashlib

class ConsistentHash:
    def __init__(self, nodes):
        self.nodes = nodes

    def get_node(self, key):
        hash_val = int(hashlib.md5(key.encode()).hexdigest(), 16)
        return self.nodes[hash_val % len(self.nodes)]