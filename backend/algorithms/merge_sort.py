from typing import Any


RISK_ORDER = {"High": 0, "Medium": 1, "Low": 2}


def _key(item: dict[str, Any]) -> tuple[int, float]:
    return (RISK_ORDER.get(item.get("risk_level", "Low"), 2), -float(item.get("importance_score", 0.0)))


def merge_sort(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if len(items) <= 1:
        return items[:]

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: list[dict[str, Any]], right: list[dict[str, Any]]) -> list[dict[str, Any]]:
    i = j = 0
    merged: list[dict[str, Any]] = []
    while i < len(left) and j < len(right):
        if _key(left[i]) <= _key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    while i < len(left):
        merged.append(left[i])
        i += 1
    while j < len(right):
        merged.append(right[j])
        j += 1
    return merged
