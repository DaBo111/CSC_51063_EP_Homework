from typing import Set, Dict


class DNACodeTree:
    def __init__(self, nodes: Set[str]):
        self.nodes = nodes
        self.current_node = None
        self.edges : Dict[str, Set[Edge]] = {}

    def add_edges(self, from_node: str, code_dict: Dict[str, str]):
        if from_node not in self.nodes:
            raise ValueError("From node not in tree")
        self.edges[from_node] = set()
        for to_symbol, codeword in code_dict.items():
            self.edges[from_node].add(Edge(to_symbol, codeword))
            # TODO: keep a bidirectional mapping for quick encoding and decoding

    def set_current_node(self, node: str):
        if node in self.nodes:
            self.current_node = node
        else:
            raise ValueError("Node not in tree")
        

class Edge:
    def __init__(self, to_symbol: str, codeword: str):
        self.to_symbol = to_symbol
        self.codeword = codeword

class DNAEncoder:
    def __init__(self, code_tree: DNACodeTree):
        self.code_tree = code_tree

    def encode(self, data: str) -> str:
        encoded_str = ""
        self.code_tree.current_node = ""
        for symbol in data:
            # print(encoded_str)
            # look for codeword corresponding to symbol from current node
            edges = self.code_tree.edges.get(self.code_tree.current_node, set())
            if not edges:
                raise ValueError("No edges found for current node")
            found = False
            for edge in edges:
                # print(edge.to_symbol, symbol)
                # print(symbol, edge.to_symbol)
                if edge.to_symbol == symbol:
                    encoded_str += edge.codeword
                    if len(self.code_tree.current_node) < 6:
                        self.code_tree.current_node += symbol
                    else:
                        self.code_tree.current_node = self.code_tree.current_node[1:] + symbol
                    found = True
                    break
            if not found:
                raise ValueError("No valid edge found for symbol from current node")
        return encoded_str
    
class DNADecoder:
    def __init__(self, code_tree: DNACodeTree):
        self.code_tree = code_tree
    
    def decode(self, encoded_str: str) -> str:
        decoded_str = ""
        self.code_tree.current_node = ""
        # huffman encoding ensures prefix-free codewords, so we can decode greedily
        considering_bits = ""
        for bit in encoded_str:
            considering_bits += bit
            edges = self.code_tree.edges.get(self.code_tree.current_node, set())
            if not edges:
                raise ValueError("No edges found for current node")
            for edge in edges:
                if edge.codeword == considering_bits:
                    decoded_str += edge.to_symbol
                    if len(self.code_tree.current_node) < 6:
                        self.code_tree.current_node += edge.to_symbol
                    else:
                        self.code_tree.current_node = self.code_tree.current_node[1:] + edge.to_symbol
                    considering_bits = ""
                    break # break early

        return decoded_str