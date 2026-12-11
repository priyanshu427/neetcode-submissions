# The diameter of a binary tree is defined as the length of the longest path between any two nodes within the tree. The path does not necessarily have to pass through the root.The length of a path between two nodes in a binary tree is the number of edges between the nodes. Note that the path can not include the same node twice.Given the root of a binary tree root, return the diameter of the tree.

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_diameter = 0

        def height(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            lh = height(node.left)
            rh = height(node.right)

            self.max_diameter = max(self.max_diameter, lh + rh)

            return 1 + max(lh, rh)

        height(root)
        return self.max_diameter


# Pattern: Bottom-Up Post-Order DFS (Dual-Purpose: Track Global Peak, Return Subtree Height)
# Time: O(n) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)
