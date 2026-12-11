# Given a binary tree, return true if it is height-balanced and false otherwise.
# A height-balanced binary tree is defined as a binary tree in which the left and right subtrees of every node differ in height by no more than 1.

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.diff = 0

        def height(node: Optional[TreeNode]) -> int:

            if not node:
                return 0

            lh = height(node.left)
            rh = height(node.right)
            self.diff = max(self.diff, abs(lh - rh))

            return 1 + max(lh, rh)

        height(root)
        if self.diff > 1:
            return False
        else:
            return True


# Pattern: Bottom-Up Post-Order DFS (Global Max Height Imbalance Tracking)
# Time: O(n) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)
