class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_linked_list(values):
    """Helper: turns a Python list [1, 2, 3] into 1 -> 2 -> 3 -> None."""
    dummy = ListNode()
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def print_linked_list(head):
    """Helper: prints 1 -> 2 -> 3 -> None so you can visually debug."""
    curr = head
    res = []
    while curr:
        res.append(str(curr.val))
        curr = curr.next
    print(" -> ".join(res) + " -> None")


def reverse_linked_list(head):
    """Core muscle memory: iterative 3-pointer reversal."""
    prev = None
    curr = head
    while curr:
        nxt = curr.next  # 1. Save the rest of the chain before cutting it
        curr.next = prev  # 2. Reverse the arrow backward
        prev = curr  # 3. Advance prev
        curr = nxt  # 4. Advance curr
    return prev  # prev is the new head


# Quick test run
head = build_linked_list([1, 2, 3, 4])
print_linked_list(head)
reversed_head = reverse_linked_list(head)
print_linked_list(reversed_head)

# doubly linked list
# class Node:
# def __init__(self, val=0):
#     self.val = val
#     self.prev = None
#     self.next = None
