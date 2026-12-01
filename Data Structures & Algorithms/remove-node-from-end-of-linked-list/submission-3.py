# Given the head of a linked list and an integer n, remove the nth node from the end of the list and return its head.
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left = dummy
        right = head

        for _ in range(n):
            right = right.next

        while right:
            left = left.next
            right = right.next

        left.next = left.next.next
        return dummy.next


# Pattern: Dummy Node + Fixed-Gap Two Pointers (or Two-Pass Length Offset)
# Time: O(n) | Space: O(1)
