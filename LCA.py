# Time: O(n)
# Space: O(h)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def lca(root, p, q):
    """
    Return LCA node.
    """
    if root is None:
        return None
    
    if root == p or root == q:
        return root
    
    left = lca(root.left, p, q)
    right = lca(root.right, p, q)

    if left and right:
        return root
    
    return left if left else right

# ---------------- TEST CASES ----------------

def run_tests():
    root = TreeNode(3)
    root.left = TreeNode(5)
    root.right = TreeNode(1)
    root.left.left = TreeNode(6)
    root.left.right = TreeNode(2)

    assert lca(root, root.left.left, root.left.right).val == 5
    assert lca(root, root.left, root.right).val == 3
    assert lca(root, root.left, root.left.left).val == 5

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()

