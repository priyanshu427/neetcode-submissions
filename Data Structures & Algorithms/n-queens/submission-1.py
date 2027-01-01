# The n-queens puzzle is the problem of placing n queens on an n x n chessboard so that no two queens can attack each other.A queen in a chessboard can attack horizontally, vertically, and diagonally.Given an integer n, return all distinct solutions to the n-queens puzzle.Each solution contains a unique board layout where the queen pieces are placed. 'Q' indicates a queen and '.' indicates an empty space.

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        cols = set()
        posDiag = set()  
        negDiag = set()  

        res = []
        board = [["."] * n for _ in range(n)]

        def dfs(r: int) -> None:
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return

            for c in range(n):
                if c in cols or (r + c) in posDiag or (r - c) in negDiag:
                    continue

                cols.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)
                board[r][c] = "Q"

                dfs(r + 1)

                cols.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)
                board[r][c] = "."

        dfs(0)
        return res


# Pattern: Row-by-Row Backtracking + O(1) Diagonal Sets (r+c, r-c)
# Time: O(n!) (n choices in row 0, at most n-2 in row 1, etc.)
# Space: O(n^2) for the board (O(n) for sets and call stack)