import sys

sys.path.append("helper/")
from huffman_stuff import Node, Leaf, huffman_tree, get_codeword
from typing import Dict

def assign_huffman_code(distr: Dict[str, float]) -> Dict[str, str]:
    """
    Assign huffman code to symbols based on their probabilities.
    distr: Dict[str, float] - symbol to probability mapping

    Returns:
        Dict[str, str] - symbol to huffman code mapping
    """
    root = huffman_tree(distr)
    code_dict = {}
    for symbol in distr:
        code_dict[symbol] = get_codeword(symbol, root)
    return code_dict
