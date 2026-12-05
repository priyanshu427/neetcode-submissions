# You are given the head of a singly linked list head and a positive integer k.
# You must reverse the first k nodes in the linked list, and then reverse the next k nodes, and so on. If there are fewer than k nodes left, leave the nodes as they are.Return the modified list after reversing the nodes in each group of k.
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            next_group = kth.next

            prev, curr = next_group, group_prev.next
            while curr != next_group:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            old_group_head = group_prev.next
            group_prev.next = kth
            group_prev = old_group_head


# Pattern: Dummy Sentinel + Group-Tail Anchor (group_prev) + In-Place K-Segment Reversal
# Time: O(n) | Space: O(1)
