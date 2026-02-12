# Time: O(n)
# Space: O(h)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def to_sum_tree(root):
    """
    Convert tree to sum tree in-place.
    Return root.
    """
    def dfs(node):
        if not node:
            return 0
        
        left_sum = dfs(node.left)
        right_sum = dfs(node.right)

        old_val = node.val
        node.val = left_sum + right_sum

        return old_val + node.val
    
    dfs(root)

    return root


# ---------------- TEST CASES ----------------

def inorder(root):
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)

def run_tests():
    #      10
    #     /  \
    #    2    6
    root = TreeNode(10, TreeNode(2), TreeNode(6))
    to_sum_tree(root)
    # Expected:
    #      8
    #     / \
    #    0   0
    assert inorder(root) == [0, 8, 0]

    # single node
    root2 = TreeNode(5)
    to_sum_tree(root2)
    assert inorder(root2) == [0]

    # bigger
    #       1
    #      / \
    #     2   3
    root3 = TreeNode(1, TreeNode(2), TreeNode(3))
    to_sum_tree(root3)
    # root becomes 2+3=5, leaves -> 0
    assert inorder(root3) == [0, 5, 0]

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
