# Given the beginning of a linked list head, return true if there is a cycle in the linked list. Otherwise, return false.
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True

        return False


# Pattern: Fast & Slow Pointers / Floyd's Tortoise and Hare (1-step vs 2-step cycle collision)
# Time: O(n) | Space: O(1)
