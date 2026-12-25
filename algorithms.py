from __future__ import annotations

from typing import Any


def fast_power_mod(base: int, exp: int, mod: int) -> int:
    if exp == 0:
        return 1 % mod

    half = fast_power_mod(base, exp // 2, mod)
    result = (half * half) % mod

    if exp % 2 == 1:
        result = (result * base) % mod

    return result


def total_file_size(node: dict[str, Any], ext: str | None = None) -> int:
    if node["type"] == "file":
        if ext is None or node["name"].endswith(ext):
            return node["size"]
        return 0

    total = node["size"] if ext is None else 0

    for child in node["children"]:
        total += total_file_size(child, ext)

    return total


def find_first_at_least(sorted_data: list[int], target: int) -> int:
    low = 0
    high = len(sorted_data)

    while low < high:
        mid = (low + high) // 2

        if sorted_data[mid] < target:
            low = mid + 1
        else:
            high = mid

    return low
