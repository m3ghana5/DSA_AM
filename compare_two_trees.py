class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def tree_diff(root1, root2):
    """
    Return list of differences between two trees.
    Each diff: (path, val1, val2)
    """
    diffs = []

    def dfs(n1, n2, path):
        if n1 is None and n2 is None:
            return
        
        v1 = n1.val if n1 else None
        v2 = n2.val if n2 else None

        if v1 != v2:
            diffs.append((path, v1, v2))

        left1 = n1.left if n1 else None
        right1 = n1.right if n1 else None
        left2 = n2.left if n2 else None
        right2 = n2.right if n2 else None

        dfs(left1, left2, path + "L")
        dfs(right1, right2, path + "R")

    
    dfs(root1, root2, "")

    return diffs




# ---------------- TEST CASES ----------------

def run_tests():
    t1 = TreeNode(1, TreeNode(2), TreeNode(3))
    t2 = TreeNode(1, TreeNode(4), TreeNode(3))

    diffs = tree_diff(t1, t2)
    assert diffs == [("L", 2, 4)]

    # missing node
    t3 = TreeNode(1, TreeNode(2))
    t4 = TreeNode(1, None, TreeNode(3))

    diffs2 = tree_diff(t3, t4)
    assert ("L", 2, None) in diffs2
    assert ("R", None, 3) in diffs2

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
