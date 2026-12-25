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
    """Return the smallest index i in [0, len(sorted_data)] such that
    sorted_data[i] >= target (or len(sorted_data) if every element is < target).

    Context (Eliminating Tail Recursion):
      Consider this tail-recursive binary search for the lower bound:

          def _rec(data, target, low, high):
              if low >= high:
                  return low
              mid = (low + high) // 2
              if data[mid] < target:
                  return _rec(data, target, mid + 1, high)
              else:
                  return _rec(data, target, low, mid)

    Requirements:
      - Eliminate tail recursion: implement ITERATIVELY using a `while` loop
        (do NOT call find_first_at_least recursively and do NOT import `bisect`).
      - Must handle empty lists, duplicate values, and targets smaller/larger
        than all elements.

    Examples:
      find_first_at_least([1, 3, 3, 3, 7, 9], 3)  -> 1
      find_first_at_least([1, 3, 3, 3, 7, 9], 4)  -> 4
      find_first_at_least([1, 3, 3, 3, 7, 9], 10) -> 6
      find_first_at_least([], 5)                  -> 0

    Target Time Complexity: O(log n) | Target Space Complexity: O(1)
    """
    # TODO (Commit 5): Implement iteratively (eliminating tail recursion) in O(log n) time, O(1) space
    pass
