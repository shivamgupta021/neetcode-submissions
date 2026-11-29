class Solution:


    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def helper(board, row, col) -> bool:
            seen = set()

            for i in range(row, row + 3):
                for j in range(col, col + 3):
                    if board[i][j] == '.':
                        continue

                    if board[i][j] in seen:
                        return False
                    seen.add(board[i][j])

            return True
        
        row, col = set(), set()

        for i in range(0, 9):
            row = set()
            for j in range(0, 9):
                if board[i][j] == '.':
                    continue
                
                if board[i][j] in row:
                    return False

                row.add(board[i][j])

        for j in range(0, 9):
            col = set()
            for i in range(0, 9):
                if board[i][j] == '.':
                    continue
                
                if board[i][j] in col:
                    return False

                col.add(board[i][j])

        for i in range(0, len(board), 3):
            for j in range(0, len(board[0]), 3):
                if not helper(board, i, j):
                    return False

        return True