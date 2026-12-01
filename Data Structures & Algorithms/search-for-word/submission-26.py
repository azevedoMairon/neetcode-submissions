class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visiteds = set()

        def backtrack(curr_row, curr_col, letter_idx):
            if (
                curr_row < 0 or curr_row >= len(board) or
                curr_col < 0 or curr_col >= len(board[0])
            ):
                return False

            if (curr_row, curr_col) in visiteds:
                return False

            if board[curr_row][curr_col] != word[letter_idx]:
                return False

            if letter_idx == len(word) - 1:
                return True

            visiteds.add((curr_row, curr_col))

            found = (
                backtrack(curr_row, curr_col - 1, letter_idx + 1) or
                backtrack(curr_row - 1, curr_col, letter_idx + 1) or
                backtrack(curr_row, curr_col + 1, letter_idx + 1) or
                backtrack(curr_row + 1, curr_col, letter_idx + 1)
            )

            visiteds.remove((curr_row, curr_col))

            return found

        for row in range(len(board)):
            for column in range(len(board[row])):
                if board[row][column] == word[0]:
                    if backtrack(row, column, 0):
                        return True

        return False