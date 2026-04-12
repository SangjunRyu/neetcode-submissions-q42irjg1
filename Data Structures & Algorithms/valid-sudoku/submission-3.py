class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 1) check horizontal lines
        for i in range(9):
            row = []
            for j in board[i]:
                if j != '.':
                    if j not in row:
                        row.append(j)
                    else:
                        return False
        # 2) check vertical lines
        for i in range(9):
            col = []
            for j in range(9):
                if board[j][i] != '.':
                    if board[j][i] not in col:
                        col.append(board[j][i])
                    else:
                        return False
        # 3) check square box
        for i in range(3):
            for j in range(3):
                seen = set()
                for k in range(3):
                    for l in range(3):
                        val = board[3*i+k][3*j+l]
                        if val != '.':
                            if val in seen:
                                return False
                            seen.add(val)
        return True

            
