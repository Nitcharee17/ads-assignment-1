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
    if len(slots) <= 1:
        return False

    ordered = sorted(slots, key=lambda s: (s[0], s[1]))
    for i in range(1, len(ordered)):
        _, prev_end = ordered[i - 1]
        curr_start, _ = ordered[i]
        if curr_start < prev_end:
            return True

    return False
