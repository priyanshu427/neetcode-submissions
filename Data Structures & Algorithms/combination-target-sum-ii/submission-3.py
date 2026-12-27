# You are given an array of positive integers candidates, which may contain duplicates, and a target integer target. Your task is to return a list of all unique combinations of candidates where the chosen numbers sum to target.Each element from candidates may be chosen at most once within a combination. The solution set must not contain duplicate combinations.

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        total = []

        def dfs(i: int, curr_sum: int) -> None:
            if curr_sum == target:
                res.append(total.copy())
                return
            if curr_sum > target or i >= len(candidates):
                return

            total.append(candidates[i])
            dfs(i + 1, curr_sum + candidates[i])

            total.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1, curr_sum)

        dfs(0, 0)
        return res


# Pattern: Backtracking Decision Tree + Sort & Skip-Duplicates on Exclude Branch
# Time: O(n * 2^n) worst-case | Space: O(n) call stack & current path