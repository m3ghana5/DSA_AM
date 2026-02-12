# CHECK THIS - DOUBTS

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_width(root):
    """
    Return maximum width of binary tree.
    """
    if not root:
        return 0
    
    q = deque([(root, 0)])
    ans = 0

    while q:
        level_len = len(q)
        _, first_idx = q[0]

        for i in range(level_len):
            node, idx = q.popleft()
            idx -= first_idx

            if node.left:
                q.append((node.left, 2 * idx))
            if node.right:
                q.append((node.right, 2 * idx + 1))

            if i == level_len - 1:
                ans = max(ans, idx + 1)

    return ans

# ---------------- TEST CASES ----------------

def run_tests():
    # Example 1
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.right.right = TreeNode(5)

    assert max_width(root) == 4

    # full tree
    root2 = TreeNode(1)
    root2.left = TreeNode(2)
    root2.right = TreeNode(3)
    root2.left.left = TreeNode(4)
    root2.left.right = TreeNode(5)
    root2.right.left = TreeNode(6)
    root2.right.right = TreeNode(7)

    assert max_width(root2) == 4

    # single node
    assert max_width(TreeNode(1)) == 1

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
