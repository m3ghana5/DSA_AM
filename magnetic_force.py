from typing import List

def max_min_distance(positions: List[int], m: int) -> int:
    positions.sort()

    low, high = 1, positions[-1] - positions[0]
    ans = 0

    while low <= high:
        mid = (low + high) // 2
        if can_place(positions, m, mid):
            ans = mid
            low = mid + 1

        else:
            high = mid - 1

    return ans

def can_place(positions: List[int], m: int, d: int) -> bool:
    count = 1
    last = positions[0]

    for p in positions[1:]:
        if p - last >= d:
            count += 1
            last = p
            if count == m:
                return True
            
    return False


def run_tests():
    assert max_min_distance([1, 2, 8, 4, 9], 3) == 3
    assert max_min_distance([1, 2, 3, 4, 5, 6, 7], 3) == 3  # 1,4,7
    assert max_min_distance([5, 4, 3, 2, 1, 1000000000], 2) == 999999999
    assert max_min_distance([1, 1, 1, 1, 1, 2], 2) == 1  # pick 1 and 2
    assert max_min_distance([1, 2], 2) == 1

    print("✅ All tests passed")

run_tests()
