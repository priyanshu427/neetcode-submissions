# You are given an array nums of integers, which may contain duplicates. Return all possible subsets.The solution must not contain duplicate subsets. You may return the solution in any order.

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        subset = []
        
        def dfs(i: int) -> None:
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            subset.append(nums[i])
            dfs(i+1)
            
            subset.pop()
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            dfs(i+1)

        dfs(0)
        return res


# Pattern: Backtracking Decision Tree + Sort & Skip-Duplicates on Exclude Branch
# Time: O(n * 2^n) worst-case (2^n subsets, copying each takes up to O(n))
# Space: O(n) call stack & current subset | O(n * 2^n) including output res