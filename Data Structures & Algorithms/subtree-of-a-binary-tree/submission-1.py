# Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.
class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def helper(r: Optional[TreeNode], s: Optional[TreeNode]) -> bool:
            if not r and not s:
                return True
            if not r or not s:
                return False
            if r.val != s.val:
                return False

            lcheck = helper(r.left, s.left)
            rcheck = helper(r.right, s.right)
            return lcheck and rcheck

        if not root:
            return False

        if helper(root, subRoot):
            return True

        left_found = self.isSubtree(root.left, subRoot)
        right_found = self.isSubtree(root.right, subRoot)

        return left_found or right_found


# Pattern: Nested Dual-DFS (Outer Tree Traversal + Inner Lockstep Same-Tree Check)
# Time: O(n * m) | Space: O(h) call stack (O(log n) balanced, O(n) skewed)
