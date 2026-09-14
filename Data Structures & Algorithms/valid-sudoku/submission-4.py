class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])

        # validate rows
        for row in range(rows): 
            row_set = set()
            for col in range(cols): 
                val = board[row][col]
                if val != '.' and val in row_set:
                    print(f"ROW {val} at {row} and {col} is repeated")
                    return False
                row_set.add(val)

        # validate cols
        for col in range(cols): 
            col_set = set()
            for row in range(rows): 
                val = board[row][col]
                if val != '.' and val in col_set:
                    print(f"COL {val} at {row} and {col} is repeated")
                    return False
                col_set.add(val)

        # validate 3x3 boxes
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                box_set = set()
                for i in range(3):
                    for j in range(3):
                        val = board[box_row + i][box_col + j]
                        if val != '.' and val in box_set:
                            print(f"BOX {val} at {box_row + i} and {box_col + j} is repeated")
                            return False
                        box_set.add(val)

        return True
