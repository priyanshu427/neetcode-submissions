# Given a 2-D grid of characters board and a string word, return true if the word is present in the grid, otherwise return false.

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visit = set()

        def dfs(r: int, c: int, i: int) -> bool:
            if i == len(word):
                return True
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or
                board[r][c] != word[i] or (r, c) in visit):
                return False

            visit.add((r, c))
            res = (
                dfs(r + 1, c, i + 1) or
                dfs(r - 1, c, i + 1) or
                dfs(r, c + 1, i + 1) or
                dfs(r, c - 1, i + 1)
            )
            visit.remove((r, c))
            return res

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
        return False


# Pattern: 2D Grid DFS Backtracking (Single-Word Index Matching)
# Time: O(M * N * 4 * 3^(L-1)) worst-case (M*N = board size, L = len(word))
# Space: O(L) call stack & visit set