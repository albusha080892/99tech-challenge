from __future__ import annotations

def sum_to_n_a(n: int) -> int:
    """
    Loop-based sum.
    Assumptions:
      - If n <= 0, return 0.
      - n is treated as int.
    """
    if n <= 0:
        return 0
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def sum_to_n_b(n: int) -> int:
    """
    Formula-based sum: n(n+1)/2
    """
    if n <= 0:
        return 0
    return n * (n + 1) // 2


def sum_to_n_c(n: int) -> int:
    """
    Divide-and-conquer recursion to show a different approach.
    """
    if n <= 0:
        return 0

    def sum_range(lo: int, hi: int) -> int:
        if lo > hi:
            return 0
        if lo == hi:
            return lo
        mid = (lo + hi) // 2
        return sum_range(lo, mid) + sum_range(mid + 1, hi)

    return sum_range(1, n)
