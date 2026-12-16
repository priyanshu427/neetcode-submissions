from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Build a sample Binary Search Tree:
#        4
#       / \
#      2   6
#     / \ / \
#    1  3 5  7
root = TreeNode(4)
root.left = TreeNode(2, TreeNode(1), TreeNode(3))
root.right = TreeNode(6, TreeNode(5), TreeNode(7))


# 1. DFS: Pre-order (Root -> Left -> Right) — top-down processing
def preorder(node):
    if not node:
        return
    print(node.val, end=" ")
    preorder(node.left)
    preorder(node.right)


# 2. DFS: In-order (Left -> Root -> Right) — gives SORTED order on a BST!
def inorder(node):
    if not node:
        return
    inorder(node.left)
    print(node.val, end=" ")
    inorder(node.right)


# 3. DFS: Post-order (Left -> Right -> Root) — bottom-up (children report to parent)
def postorder(node):
    if not node:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.val, end=" ")


# 4. BFS: Level-order (Layer by layer using a queue)
def level_order(root):
    if not root:
        return []
    res = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):  # snapshot current level size!
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res


print("Pre-order: ", end="")
preorder(root)  # 4 2 1 3 6 5 7
print("\nIn-order:  ", end="")
inorder(root)  # 1 2 3 4 5 6 7
print("\nPost-order:", end="")
postorder(root)  # 1 3 2 5 7 6 4
print("\nLevel-order:", level_order(root))  # [[4], [2, 6], [1, 3, 5, 7]]
