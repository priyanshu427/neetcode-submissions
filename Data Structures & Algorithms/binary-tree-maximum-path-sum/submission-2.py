# Given the root of a non-empty binary tree, return the maximum path sum of any non-empty path.
# A path in a binary tree is a sequence of nodes where each pair of adjacent nodes has an edge connecting them. A node can not appear in the sequence more than once. The path does not necessarily need to include the root.The path sum of a path is the sum of the node's values in the path.

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxsum = root.val

        def helper(r: Optional[TreeNode]) -> int:
            if not r:
                return 0

            left_gain = max(helper(r.left), 0)
            right_gain = max(helper(r.right), 0)

            arch_sum = r.val + left_gain + right_gain
            self.maxsum = max(arch_sum, self.maxsum)

            return r.val + max(left_gain, right_gain)

        helper(root)
        return self.maxsum


# Pattern: Bottom-Up Post-Order DFS (Dual-Role: Global Arch Update vs. Single-Leg Return)
# Time: O(n) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)