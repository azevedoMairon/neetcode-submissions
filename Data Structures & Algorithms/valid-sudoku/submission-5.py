class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenValuesInRow = {}
        seenValuesInColumn = {}
        seenValuesInSubBox = {}

        for r in range(9):
            for c in range(9):
                value = board[r][c]
                subBoxKey = (r // 3, c // 3)

                if value == ".":
                    continue

                seenValuesInRow.setdefault(r, set())
                seenValuesInColumn.setdefault(c, set())
                seenValuesInSubBox.setdefault(subBoxKey, set())

                if value in seenValuesInRow[r]:
                    return False
                if value in seenValuesInColumn[c]:
                    return False
                if value in seenValuesInSubBox[subBoxKey]:
                    return False

                seenValuesInRow[r].add(value)
                seenValuesInColumn[c].add(value)
                seenValuesInSubBox[subBoxKey].add(value)

        return True