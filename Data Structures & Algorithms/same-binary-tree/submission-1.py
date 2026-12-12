# Given the roots of two binary trees p and q, return true if the trees are equivalent, otherwise return false.Two binary trees are considered equivalent if they share the exact same structure and the nodes have the same values.
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True

        if not p or not q or p.val != q.val:
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


# Pattern: Simultaneous Dual-Tree Pre-Order DFS (Lockstep Pointer Comparison)
# Time: O(n) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)
