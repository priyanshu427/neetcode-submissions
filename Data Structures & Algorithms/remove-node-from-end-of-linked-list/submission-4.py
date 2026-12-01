class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # two pass approach
        curr = head
        length = 0
        while curr:
            curr = curr.next
            length += 1

        index = length - n
        if index == 0:
            return head.next

        count = 0
        prev = None
        curr = head
        while curr:
            if count == index:
                prev.next = curr.next
                break
            prev = curr
            curr = curr.next
            count += 1

        return head