import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from algorithms.binary_search import binary_search_contains
from algorithms.huffman import huffman_encode
from algorithms.kmp import kmp_search
from algorithms.lcs import lcs_length
from algorithms.merge_sort import merge_sort


def test_merge_sort_order():
    data = [
        {"risk_level": "Low", "importance_score": 0.1},
        {"risk_level": "High", "importance_score": 0.2},
        {"risk_level": "Medium", "importance_score": 0.9},
    ]
    out = merge_sort(data)
    assert out[0]["risk_level"] == "High"


def test_binary_search():
    assert binary_search_contains(["fine", "penalty", "termination"], "penalty") == 1


def test_kmp():
    assert kmp_search("penalty clause", "penalty") == [0]


def test_lcs():
    assert lcs_length("abcde", "ace") == 3


def test_huffman():
    enc, codebook = huffman_encode("legal")
    assert len(enc) > 0
    assert len(codebook) > 0
