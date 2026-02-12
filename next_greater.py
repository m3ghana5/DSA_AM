def next_greater(nums):
    """
    Return list of next greater elements.
    """
    n = len(nums)
    res = [-1] * n
    stack = []

    for i in range(n - 1, -1, -1):
        while stack and stack[-1] <= nums[i]:
            stack.pop()

        res[i] = stack[-1] if stack else -1
        stack.append(nums[i])

    return res


# ---------------- TEST CASES ----------------

def run_tests():
    assert next_greater([2,1,2,4,3]) == [4,2,4,-1,-1]
    assert next_greater([1,2,3]) == [2,3,-1]
    assert next_greater([3,2,1]) == [-1,-1,-1]
    assert next_greater([5]) == [-1]
    assert next_greater([]) == []

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
