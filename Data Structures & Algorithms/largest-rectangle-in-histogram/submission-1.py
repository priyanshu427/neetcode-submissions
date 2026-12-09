# You are given an array of integers heights where heights[i] represents the height of a bar. The width of each bar is 1.Return the area of the largest rectangle that can be formed among the bars.
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                max_area = max(max_area, height * (i - idx))
                start = idx
            stack.append((start, h))

        n = len(heights)
        for idx, height in stack:
            max_area = max(max_area, height * (n - idx))

        return max_area


# Pattern: Monotonic Increasing Stack with Inherited Left-Boundary Index
# Time: O(n) | Space: O(n)
