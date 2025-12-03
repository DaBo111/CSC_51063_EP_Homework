import numpy as np
from typing import Dict
from heapq import heappop, heappush, heapify

class Node:
    def __init__(self, val = None, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.val < other.val
    
    def __le__(self, other):
        return self.val <= other.val

class Leaf:
    def __init__(self, val = None, lab = None):
        self.val = val
        self.lab = lab

    def __lt__(self, other):
        return self.val < other.val
    
    def __le__(self, other):
        return self.val <= other.val


def calc_entropy(src: Dict[str, int]):
    return sum([v * np.log2(v) for v in src.values()])


def huffman_tree(src: Dict[str, int]):
    # We will use a min heap
    src = [Leaf(val = v, lab = k) for k, v in src.items()]
    heapify(src)
    while len(src) >= 2:
        left_child = heappop(src)
        right_child = heappop(src)
        curr_node = Node(val = left_child.val + right_child.val, left = left_child, right = right_child)
        heappush(src, curr_node)

    # return root node
    return src[0]

def get_codeword(word, root):
    return dfs(root, "", word)

def dfs(curr_node, prefix, target):
    if isinstance(curr_node, Leaf):
        if curr_node.lab == target:
            return prefix
        return -1
    right_search = dfs(curr_node.right, prefix + "1", target)
    return right_search if right_search != -1 else dfs(curr_node.left, prefix + "0", target)