# You are given two non-empty linked lists, l1 and l2, where each represents a non-negative integer.
# The digits are stored in reverse order.Return the sum of the two numbers as a linked list.
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            v1, v2 = 0, 0
            if l1:
                v1 = l1.val
                l1 = l1.next
            if l2:
                v2 = l2.val
                l2 = l2.next

            total = v1 + v2 + carry
            carry = total // 10
            digit = total % 10

            curr.next = ListNode(digit)
            curr = curr.next

        return dummy.next


# Pattern: Dummy Head + Digit-by-Digit Carry Addition (simultaneous linked list traversal)
# Time: O(max(n, m)) | Space: O(1) auxiliary (O(max(n, m)) for output list)
