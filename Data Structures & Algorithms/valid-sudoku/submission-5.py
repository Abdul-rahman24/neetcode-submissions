class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        row=[set() for _ in range(9)]
        col=[set() for _ in range(9)]
        boxes=[set() for _ in range(9)]

        for rows in range(len(board)):
            for cols in range(len(board[1])):

                if board[rows][cols]==".":
                    continue

                if board[rows][cols] in row[rows]:
                    return False

                if board[rows][cols] in col[cols]:
                    return False

                box=(rows//3)*3+(cols//3)

                if board[rows][cols] in boxes[box]:
                    return False

                row[rows].add(board[rows][cols])
                col[cols].add(board[rows][cols])
                boxes[box].add(board[rows][cols])
        return True
        