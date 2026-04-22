def binary_search_contains(sorted_terms: list[str], target: str) -> int:
    left, right = 0, len(sorted_terms) - 1
    target_lower = target.lower()
    while left <= right:
        mid = (left + right) // 2
        term = sorted_terms[mid].lower()
        if term == target_lower:
            return mid
        if term < target_lower:
            left = mid + 1
        else:
            right = mid - 1
    return -1
