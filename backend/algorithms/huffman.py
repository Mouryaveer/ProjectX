import heapq
from collections import Counter


class Node:
    def __init__(self, freq: int, char: str | None = None, left: "Node | None" = None, right: "Node | None" = None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other: "Node") -> bool:
        return self.freq < other.freq


def _build_tree(text: str) -> Node | None:
    if not text:
        return None
    heap = [Node(freq, char) for char, freq in Counter(text).items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        heapq.heappush(heap, Node(left.freq + right.freq, left=left, right=right))

    return heap[0]


def _codes(node: Node | None, prefix: str = "", out: dict[str, str] | None = None) -> dict[str, str]:
    if out is None:
        out = {}
    if node is None:
        return out
    if node.char is not None:
        out[node.char] = prefix or "0"
        return out
    _codes(node.left, prefix + "0", out)
    _codes(node.right, prefix + "1", out)
    return out


def huffman_encode(text: str) -> tuple[str, dict[str, str]]:
    tree = _build_tree(text)
    codebook = _codes(tree)
    encoded = "".join(codebook[ch] for ch in text)
    return encoded, codebook
