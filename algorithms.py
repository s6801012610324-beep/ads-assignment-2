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
    """Compute total disk usage (in KB) of a nested folder/file tree using MULTIPLE recursion.

    Node schema:
      - File node:
          {"type": "file", "name": "lab1.py", "size": 12}
      - Folder node:
          {"type": "folder", "name": "labs", "size": 4, "children": [ ... ]}

    Rules:
      - Must be implemented recursively.
      - If ext is None:
          Return the total size of ALL folders (including their own metadata `size`)
          and ALL files inside `node`'s subtree.
      - If ext is a string (e.g., ".py", ".html"):
          Return the total size of ONLY file nodes whose `name` ends with `ext`
          (case-sensitive). Do NOT include folder metadata sizes when filtering by ext.
      - A folder may have an empty `children` list [].

    Target Time Complexity: O(N), where N is the total number of nodes in the tree.
    """
    # TODO (Commit 4): Implement multiple recursion over folder children
    pass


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
