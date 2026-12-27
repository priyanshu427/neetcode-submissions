# Given an array nums of unique integers, return all the possible permutations. You may return the answer in any order.

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        store = []
        check = [False] * len(nums)

        def dfs() -> None:
            if len(store) == len(nums):
                res.append(store.copy())
                return

            for i in range(len(nums)):
                if check[i]:
                    continue

                check[i] = True
                store.append(nums[i])

                dfs()

                store.pop()
                check[i] = False

        dfs()
        return res


# Pattern: Backtracking with Full-Array Loop + Used/Visited Boolean Array
# Time: O(n * n!) (n! permutations, copying each takes O(n))
# Space: O(n) call stack, store, and check array (excluding output res)