# You are given a string digits made up of digits from 2 through 9 inclusive. Each digit (not including 1) is mapped to a set of characters as shown below: A digit could represent any one of the characters it maps to.Return all possible letter combinations that digits could represent. 

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        res = []
        store = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
        }

        def dfs(i: int, s: str) -> None:
            if len(s) == len(digits):
                res.append(s)
                return

            for c in store[digits[i]]:
                dfs(i + 1, s + c)

        dfs(0, "")
        return res


# Pattern: Backtracking Mapping Choice (Loop Over Characters of digits[i])
# Time: O(n * 4^n) worst-case (n = len(digits); up to 4 choices per digit, O(n) to build each string)
# Space: O(n) call stack (excluding output res)