# Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed) in the tree.

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.store = []

        def helper(r: Optional[TreeNode]) -> None:

            if not r:
                return

            helper(r.left)
            self.store.append(r.val)
            helper(r.right)

        helper(root)
        return self.store[k - 1]


# Pattern: Recursive In-Order DFS (Full Sorted Array Materialization)
# Time: O(n) | Space: O(n) array storage + O(h) call stack
