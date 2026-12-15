# You are given two integer arrays preorder and inorder.
# preorder is the preorder traversal of a binary tree
# inorder is the inorder traversal of the same tree
# Both arrays are of the same size and consist of unique values.
# Rebuild the binary tree from the preorder and inorder traversals and return its root.

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_idx = {}
        for i,val in enumerate(inorder): # inorder_idx = {val: i for i, val in enumerate(inorder)}
            inorder_idx[val] = i
        self.pre = 0

        def helper(left: int,right: int)-> Optional[TreeNode]:
            if left > right:
                return None

            root_val = preorder[self.pre]
            root = TreeNode(root_val)
            self.pre +=1

            mid = inorder_idx[root_val]
            root.left = helper(left,mid-1)
            root.right = helper(mid+1,right)

            return root
        return helper(0, len(preorder) - 1)
        
        
# Pattern: Top-Down Pre-Order DFS (Hash Map Index Lookup + Inorder Window Partitioning)
# Time: O(n) | Space: O(n) hash map + O(h) call stack