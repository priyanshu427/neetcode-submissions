class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k
        self.ans = -1

        def helper(r: Optional[TreeNode]) -> None:
            if not r or self.k == 0:
                return

            helper(r.left)

            self.k -= 1
            if self.k == 0:
                self.ans = r.val
                return

            helper(r.right)

        helper(root)
        return self.ans


# Pattern: Recursive In-Order DFS (Early-Exit Countdown Without Array Allocation)
# Time: O(h + k) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)