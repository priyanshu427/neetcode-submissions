# Given a binary tree root, return the level order traversal of it as a nested list, where each sublist contains the values of nodes at a particular level in the tree, from left to right.

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = deque([root])
        res = []
        while q:
            level = []
            for _ in range(len(q)):
                curr = q.popleft()
                level.append(curr.val)
                
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
                
            res.append(level)
        return res

# Pattern: Level-Order BFS (FIFO Deque Queue with Level-Size Snapshot)
# Time: O(n) | Space: O(w) queue width (O(n/2) = O(n) on balanced bottom level, O(1) skewed)