class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(0, 9):
            numSet = set()
            for c in range(0, 9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in numSet:
                    return False
                numSet.add(board[r][c])

        for c in range(0, 9):
            numSet = set()
            for r in range(0, 9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in numSet:
                    return False
                numSet.add(board[r][c])

        for b_r in range(0, 3):
            for b_c in range(0, 3):
                numSet = set()
                for r in range(0, 3):
                    for c in range(0, 3):
                        if board[3 * b_r + r][3 * b_c + c] == '.':
                            continue
                        if board[3 * b_r + r][3 * b_c + c] in numSet:
                            return False
                        numSet.add(board[3 * b_r + r][3 * b_c + c])
                        
        return True