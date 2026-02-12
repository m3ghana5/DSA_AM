def search_rotated(nums, target):
    """
    Return True if target exists in rotated sorted array nums, else False.
    """
    
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return True
        
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1

        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return False


# ---------------- TEST CASES (already written) ----------------

def run_tests():
    arr1 = [4,5,6,7,8,9,10,1,2,3]
    assert search_rotated(arr1, 5) == True
    assert search_rotated(arr1, 10) == True
    assert search_rotated(arr1, 12) == False
    assert search_rotated(arr1, 1) == True
    assert search_rotated(arr1, 3) == True

    arr2 = [10,1,2,3,4,5,6,7,8,9]
    assert search_rotated(arr2, 10) == True
    assert search_rotated(arr2, 6) == True
    assert search_rotated(arr2, 11) == False

    # edge cases
    assert search_rotated([], 1) == False
    assert search_rotated([1], 1) == True
    assert search_rotated([1], 2) == False

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
