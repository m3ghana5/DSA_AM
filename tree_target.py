from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def exists_in_tree(root: TreeNode, target: int) -> bool:
    """
    Return True if target exists in the binary tree, else False.
    """
    # if root is None:
    #     return False
    
    # q = deque([root])
    # while q:
    #     node = q.popleft()
    #     if node.val == target:
    #         return True
    #     if node.left:
    #         q.append(node.left)
    #     if node.right:
    #         q.append(node.right)

    # return False
    
    if root is None:
        return False
    
    if root.val == target:
        return True
    
    return (exists_in_tree(root.left, target) or exists_in_tree(root.right, target))


# ----------------- TEST CASES (already written) -----------------

def build_tree_level_order(arr):
    """
    Build tree from level order list where None means missing node.
    Example: [1,2,3,None,4] => root 1, left 2, right 3, 2.right = 4
    """
    if not arr or arr[0] is None:
        return None
    root = TreeNode(arr[0])
    q = deque([root])
    i = 1
    while q and i < len(arr):
        node = q.popleft()
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            q.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            q.append(node.right)
        i += 1
    return root

def run_tests():
    # Tree from your screenshot:
    #        12
    #      /    \
    #    13      10
    #           /  \
    #         14    15
    #        / \    / \
    #      21  24  22  23
    root = TreeNode(12)
    root.left = TreeNode(13)
    root.right = TreeNode(10)
    root.right.left = TreeNode(14, TreeNode(21), TreeNode(24))
    root.right.right = TreeNode(15, TreeNode(22), TreeNode(23))

    assert exists_in_tree(root, 14) == True
    assert exists_in_tree(root, 13) == True
    assert exists_in_tree(root, 99) == False

    # Edge cases
    assert exists_in_tree(None, 1) == False
    assert exists_in_tree(TreeNode(5), 5) == True
    assert exists_in_tree(TreeNode(5), 6) == False

    # Generic build test
    root2 = build_tree_level_order([1, 2, 3, None, 4])
    assert exists_in_tree(root2, 4) == True
    assert exists_in_tree(root2, 10) == False

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
