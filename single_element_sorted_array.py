# PRACTICE THIS

def single_non_duplicate(nums):
    """
    Return the single element in sorted array where all others appear twice.
    """
    left, right = 0, len(nums) - 1

    while left < right:
        mid = (left + right) // 2

        if mid % 2 == 1:
            mid -= 1

        if nums[mid] == nums[mid + 1]:
            left = mid + 2
        else:
            right = mid
        
    return nums[left]


# ---------------- TEST CASES ----------------

def run_tests():
    assert single_non_duplicate([1,1,2,3,3]) == 2
    assert single_non_duplicate([0,0,1]) == 1
    assert single_non_duplicate([5,6,6,7,7]) == 5
    assert single_non_duplicate([1,1,2,2,3,3,4]) == 4
    assert single_non_duplicate([9]) == 9

    # larger
    assert single_non_duplicate([1,1,2,2,3,4,4,5,5]) == 3

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
