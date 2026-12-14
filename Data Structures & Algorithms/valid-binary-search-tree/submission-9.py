# Given the root of a binary tree, return true if it is a valid binary search tree, otherwise return false.A valid binary search tree satisfies the following constraints:
# The left subtree of every node contains only nodes with keys less than the node's key.
# The right subtree of every node contains only nodes with keys greater than the node's key.
# Both the left and right subtrees are also binary search trees.

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def helper(node: Optional[TreeNode], low: float, high: float) -> bool:
            if not node:
                return True

            if not (low < node.val < high):
                return False

            left_ok = helper(node.left, low, node.val)
            right_ok = helper(node.right, node.val, high)

            return left_ok and right_ok

        return helper(root, float("-inf"), float("inf"))


# Pattern: Top-Down Pre-Order DFS (Range Boundary Propagation)
# Time: O(n) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)
