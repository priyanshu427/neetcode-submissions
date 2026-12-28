# You are given an integer n. Return all well-formed parentheses strings that you can generate with n pairs of parentheses.

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(pairs: str, open_n: int, close_n: int) -> None:
            if open_n == n and close_n == n:
                res.append(pairs)
                return

            if open_n < n:
                dfs(pairs + "(", open_n + 1, close_n)

            if close_n < open_n:
                dfs(pairs + ")", open_n, close_n + 1)

        dfs("", 0, 0)
        return res


# Pattern: Backtracking with Validity Pruning (open < n, close < open)
# Time: O(4^n / sqrt(n)) (Catalan number — total valid combinations)
# Space: O(n) call stack (max depth 2n)