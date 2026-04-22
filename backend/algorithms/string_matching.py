def brute_force_search(text: str, pattern: str) -> list[int]:
    hits: list[int] = []
    n, m = len(text), len(pattern)
    if m == 0:
        return hits
    for i in range(n - m + 1):
        if text[i : i + m].lower() == pattern.lower():
            hits.append(i)
    return hits


def _lps(pattern: str) -> list[int]:
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps


def kmp_search(text: str, pattern: str) -> list[int]:
    if not pattern:
        return []
    text = text.lower()
    pattern = pattern.lower()
    lps = _lps(pattern)
    i = j = 0
    hits: list[int] = []

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                hits.append(i - j)
                j = lps[j - 1]
        elif j:
            j = lps[j - 1]
        else:
            i += 1
    return hits
