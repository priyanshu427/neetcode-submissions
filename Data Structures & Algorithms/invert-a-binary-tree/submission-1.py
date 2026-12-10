# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# You are given the root of a binary tree root. Invert the binary tree and return its root.

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        if not root:
            return None

        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root


# Pattern: Top-Down Pre-Order DFS + Simultaneous Child Pointer Swap
# Time: O(n) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)
