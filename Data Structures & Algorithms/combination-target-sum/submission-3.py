# You are given an array of distinct integers nums and a target integer target. Your task is to return a list of all unique combinations of nums where the chosen numbers sum to target.

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        total = []
        
        def dfs(i: int, cur_sum: int) -> None:
            if cur_sum == target:
                res.append(total.copy())
                return
            if cur_sum > target or i >= len(nums):
                return

            total.append(nums[i])
            dfs(i, cur_sum + nums[i])

            total.pop()
            dfs(i + 1, cur_sum)

        dfs(0, 0)
        return res


# Pattern: Backtracking Decision Tree (Unbounded Knapsack — Include Same Index i / Skip to i + 1)
# Time: O(2^(T/M)) | Space: O(T/M) call stack & current path (T = target, M = min(nums))
