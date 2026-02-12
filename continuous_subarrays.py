# CHECK THIS - DOUBTS

from collections import deque

def count_subarrays(nums, k):
    """
    Return number of subarrays where max(nums[i..j]) - min(nums[i..j]) <= k
    """
    min_dq = deque()
    max_dq = deque()

    left = 0
    ans = 0

    for right, val in enumerate(nums):
        while min_dq and nums[min_dq[-1]] > val:
            min_dq.pop()
        min_dq.append(right)

        while max_dq and nums[max_dq[-1]] < val:
            max_dq.pop()
        max_dq.append(right)

        while nums[max_dq[0]] - nums[min_dq[0]] > k:
            left += 1
            if min_dq[0] < left:
                min_dq.popleft()
            if max_dq[0] < left:
                max_dq.popleft()

        ans += (right - left + 1)

    return ans 


# ---------------- TEST CASES ----------------

def run_tests():
    assert count_subarrays([5,4,2,4], 2) == 8
    assert count_subarrays([1], 0) == 1
    assert count_subarrays([1,1,1], 0) == 6
    assert count_subarrays([1,2,3], 1) == 5
    assert count_subarrays([10,1,2,4,7,2], 5) == 14

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
