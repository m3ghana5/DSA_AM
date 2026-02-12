from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def spiral_traversal(root: TreeNode):
    """
    Return spiral order traversal of binary tree
    """
    if not root:
        return []
    
    stack1 = [root]
    stack2 = []

    result = []

    while stack1 or stack2:

        while stack1:
            node = stack1.pop()
            result.append(node.val)

            if node.left:
                stack2.append(node.left)
            if node.right:
                stack2.append(node.right)

        while stack2:
            node = stack2.pop()
            result.append(node.val)
            
            if node.right:
                stack1.append(node.right)
            if node.left:
                stack1.append(node.left)

    return result

def run_tests():
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.left = TreeNode(6)
    root.right.right = TreeNode(7)

    assert spiral_traversal(root) == [1, 3, 2, 4, 5, 6, 7]

    print("Tests passed ✅")

run_tests()
