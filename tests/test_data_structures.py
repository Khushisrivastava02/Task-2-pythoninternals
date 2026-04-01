import pytest
from data_structures.q8_lru import LRUCache
from data_structures.q9_trie import Trie
from data_structures.q10_heap import MinHeap
from data_structures.q11_insert_delete_random import RandomizedSet
from data_structures.q12_immutability import ImmutableExample
from data_structures.q13_consistent_hashing import ConsistentHashRing

# Test LRU Cache (q8)
def test_lru_cache():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) is None

# Test Trie (q9)
def test_trie():
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") is True
    assert trie.starts_with("app") is True

# Test MinHeap (q10)
def test_min_heap():
    heap = MinHeap()
    heap.insert(5)
    heap.insert(3)
    heap.insert(4)
    assert heap.extract_min() == 3

# Test RandomizedSet (q11)
def test_randomized_set():
    rs = RandomizedSet()
    rs.insert(1)
    rs.insert(2)
    rs.remove(1)
    vals = rs.get_all()
    assert 2 in vals
    assert 1 not in vals

# Test Immutability (q12)
def test_immutability():
    obj = ImmutableExample(10)
    with pytest.raises(AttributeError):
        obj.value = 20  # Should not allow changing

# Test Consistent Hashing (q13)
def test_consistent_hashing():
    ring = ConsistentHashRing()
    ring.add_node("Node1")
    ring.add_node("Node2")
    node_for_key = ring.get_node("mykey")
    assert node_for_key in ["Node1", "Node2"]