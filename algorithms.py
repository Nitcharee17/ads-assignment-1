from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    if k <= 0 or low > high:
        return 0

    first = low if low % k == 0 else ((low // k) + 1) * k
    last = (high // k) * k

    if first > last:
        return 0

    count = (last - first) // k + 1
    return count * (first + last) // 2


def find_balance_point(weights: list[int]) -> int:
    total = sum(weights)
    left_sum = 0

    for i, w in enumerate(weights):
        right_sum = total - left_sum - w
        if left_sum == right_sum:
            return i
        left_sum += w

    return -1


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # TODO (Commit 5): Implement in O(n log n) time without checking all pairs
    pass
