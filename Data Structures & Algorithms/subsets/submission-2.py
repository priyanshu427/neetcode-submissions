# Given an array nums of unique integers, return all possible subsets of nums.The solution set must not contain duplicate subsets. You may return the solution in any order.

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i: int) -> None:
            if i >= len(nums):
                res.append(subset.copy())
                return

            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)
           
        dfs(0)
        return res


# Pattern: Backtracking Decision Tree (Include / Exclude per Index)
# Time: O(n * 2^n) (2^n subsets, copying each takes up to O(n))
# Space: O(n) call stack + O(n) current subset