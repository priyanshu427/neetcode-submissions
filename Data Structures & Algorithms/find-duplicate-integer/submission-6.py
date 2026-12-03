# You are given an array of integers nums containing n + 1 integers. Each integer in nums is in the range [1, n] inclusive.There is exactly one repeated integer in nums, and every other integer appears at most once.Return the repeated integer.
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow


# Pattern: Floyd's Cycle Detection Phase 1 + Phase 2 Entrance (index -> nums[index] linked list)
# Time: O(n) | Space: O(1)
