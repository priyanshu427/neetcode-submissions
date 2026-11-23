from collections import deque

# 1. Initialization
q = deque()  # Empty deque
q = deque([1, 2, 3])  # From a list or any iterable
q = deque(maxlen=3)  # Fixed-size window (auto-evicts opposite end when full)

# 2. Insertion — O(1)
q.append(4)  # Add to right end (tail)
q.appendleft(0)  # Add to left end (head)
q.extend([5, 6])  # Append multiple items to right
q.extendleft([-1, -2])  # Append multiple items to left (reverses order: [-2, -1, ...])

# 3. Removal — O(1) (Raises IndexError if empty, so always check `if q:` first)
right_val = q.pop()  # Remove and return rightmost item
left_val = q.popleft()  # Remove and return leftmost item
q.clear()  # Empty the entire deque

# 4. Peeking at Ends — O(1)
front = q[0]  # Peek leftmost item without removing
back = q[-1]  # Peek rightmost item without removing

# 5. Utility & Checks
len(q)  # Current number of elements — O(1)
if q:  # Truthy check (True if non-empty) — O(1)
    pass
q.rotate(1)  # Rotate right by k steps (k < 0 rotates left) — O(k)

# ---------------------------------------------------------
# 6. Core DSA Patterns Using deque
# ---------------------------------------------------------

# Pattern A: Standard BFS (Trees & Graphs) — FIFO Queue
queue = deque([root])
while queue:
    node = queue.popleft()
    # process node, then queue.append(child)

# Pattern B: Monotonic Decreasing Deque (Sliding Window Maximum)
# Stores indices so values nums[q[0]] >= nums[q[1]] >= ...
dq = deque()
for r, num in enumerate(nums):
    while dq and nums[dq[-1]] < num:  # Pop smaller elements from back
        dq.pop()
    dq.append(r)
    if dq[0] < l:  # Evict out-of-bounds index from front
        dq.popleft()
