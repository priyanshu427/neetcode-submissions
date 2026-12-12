# Given the roots of two binary trees p and q, return true if the trees are equivalent, otherwise return false.Two binary trees are considered equivalent if they share the exact same structure and the nodes have the same values.
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True

        if not p or not q:
            return False

        if p.val != q.val:
            return False

        left_same = self.isSameTree(p.left, q.left)
        right_same = self.isSameTree(p.right, q.right)

        return left_same and right_same


# Pattern: Simultaneous Dual-Tree Pre-Order DFS (Lockstep Pointer Comparison)
# Time: O(n) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)
