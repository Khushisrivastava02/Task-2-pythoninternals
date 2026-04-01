import pytest
from algorithms.q14_kth_largest import find_kth_largest
from algorithms.q15_quick_sort import quick_sort
from algorithms.q16_longest_substring import longest_unique_substring
from algorithms.q17_cycle_detection import has_cycle
from algorithms.q18_topological_sort import topological_sort
from algorithms.q19_number_of_islands import num_islands
from algorithms.q20_coin_change import coin_change

# Test Kth Largest Element (q14)
def test_find_kth_largest():
    arr = [3,2,1,5,6,4]
    assert find_kth_largest(arr, 2) == 5

# Test Quick Sort (q15)
def test_quick_sort():
    arr = [3,1,4,2]
    sorted_arr = quick_sort(arr)
    assert sorted_arr == [1,2,3,4]

# Test Longest Substring Without Repeating Characters (q16)
def test_longest_unique_substring():
    s = "abcabcbb"
    assert longest_unique_substring(s) == 3

# Test Cycle Detection (q17)
def test_cycle_detection():
    graph_with_cycle = {0:[1], 1:[2], 2:[0]}
    graph_without_cycle = {0:[1], 1:[2], 2:[]}
    assert has_cycle(graph_with_cycle) is True
    assert has_cycle(graph_without_cycle) is False

# Test Topological Sort (q18)
def test_topological_sort():
    graph = {5:[2,0], 4:[0,1], 2:[3], 3:[1], 1:[], 0:[]}
    sorted_nodes = topological_sort(graph)
    # Valid topological sort check
    assert sorted_nodes.index(5) < sorted_nodes.index(2)
    assert sorted_nodes.index(4) < sorted_nodes.index(0)

# Test Number of Islands (q19)
def test_num_islands():
    grid = [
        ["1","1","0","0"],
        ["1","1","0","0"],
        ["0","0","1","0"],
        ["0","0","0","1"]
    ]
    assert num_islands(grid) == 3

# Test Coin Change (q20)
def test_coin_change():
    coins = [1,2,5]
    amount = 11
    assert coin_change(coins, amount) == 3  # 5+5+1