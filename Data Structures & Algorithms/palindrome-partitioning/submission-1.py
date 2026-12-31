# Given a string s, split s into substrings where every substring is a palindrome. Return all possible lists of palindromic substrings.

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        part = []

        def is_pali(l: int, r: int) -> bool:
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        def dfs(i: int) -> None:
            if i >= len(s):
                res.append(part.copy())
                return

            for j in range(i, len(s)):
                if is_pali(i, j):
                    part.append(s[i : j + 1])
                    dfs(j + 1)
                    part.pop()

        dfs(0)
        return res


# Pattern: Backtracking Partitioning (Try Every Cut i..j + Early Palindrome Pruning)
# Time: O(n * 2^n) worst-case (2^(n-1) possible cut combinations, O(n) slicing/copying)
# Space: O(n) call stack & current partition (excluding output res)