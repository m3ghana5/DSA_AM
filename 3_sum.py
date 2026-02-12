from typing import List

def three_sum_target(prices: List[int], target: int) -> List[List[int]]:
    """
    Return all unique triplets [a, b, c] such that a + b + c == target.
    Triplets should be unique regardless of order.
    """
    prices.sort()
    n = len(prices)
    res: List[List[int]] = []

    for i in range(n - 2):
        if i > 0 and prices[i] == prices[i - 1]:
            continue

        l, r = i + 1, n - 1
        while l < r:
            s = prices[i] + prices[l] + prices[r]

            if s == target:
                res.append([prices[i], prices[l], prices[r]])

                l += 1
                r -= 1

                while l < r and prices[l] == prices[l - 1]:
                    l += 1
                
                while l < r and prices[r] == prices[r + 1]:
                    r -= 1

            elif s < target:
                l += 1
            else:
                r -= 1

    return res

def _normalize(ans):
    return sorted([sorted(t) for t in ans])

def run_tests():
    tests = [
        # basic
        ([1, 2, -1, 0, -2, 3, 1], 2, [[-2, 1, 3], [-1, 0, 3], [-1, 1, 2], [0, 1, 1]]),

        # duplicates heavy
        ([0, 0, 0, 0, 0], 0, [[0, 0, 0]]),

        # no solution
        ([1, 2, 4, 5], 100, []),

        # negative + duplicates
        ([-1, -1, -1, 2, 2, 0, 1], 0, [[-1, -1, 2], [-1, 0, 1]]),

        # mixed, multiple answers
        ([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 4], 0,
         [[-4, 0, 4], [-4, 1, 3], [-4, 2, 2], [-2, -2, 4], [-2, 0, 2]]),
    ]

    for i, (arr, target, expected) in enumerate(tests, 1):
        got = three_sum_target(arr, target)
        if _normalize(got) != _normalize(expected):
            print(f"❌ Test {i} failed")
            print("arr:", arr, "target:", target)
            print("expected:", expected)
            print("got     :", got)
            return
    print("✅ All tests passed")

run_tests()
