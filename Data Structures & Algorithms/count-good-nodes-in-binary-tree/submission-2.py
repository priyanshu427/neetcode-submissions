# Within a binary tree, a node x is considered good if the path from the root of the tree to the node x contains no nodes with a value greater than the value of node x. Given the root of a binary tree root, return the number of good nodes within the tree.

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0

        def helper(r: Optional[TreeNode], max_so_far: int) -> None:
            if not r:
                return

            if r.val >= max_so_far:
                self.count += 1
                max_so_far = r.val

            helper(r.left, max_so_far)
            helper(r.right, max_so_far)

        helper(root, root.val)
        return self.count


# Pattern: Top-Down Pre-Order DFS (Path-Scoped Max Parameter Propagation)
# Time: O(n) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)
