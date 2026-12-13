# You are given the root of a binary tree. Return only the values of the nodes that are visible from the right side of the tree, ordered from top to bottom.

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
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
            res.append(level[-1])
        return res


# Pattern: Level-Order BFS (FIFO Deque Queue Taking Rightmost Node per Level)
# Time: O(n) | Space: O(w) queue width (O(n/2) = O(n) on balanced bottom level, O(1) skewed)
