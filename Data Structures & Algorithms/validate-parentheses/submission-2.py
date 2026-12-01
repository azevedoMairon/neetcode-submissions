class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        opening = {"(", "[", "{"}
        closing_to_opening = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        stack = []
        for bracket in s:
            if bracket in opening:
                stack.append(bracket)
            else:
                if not stack:
                    return False

                top = stack.pop()
                if top != closing_to_opening[bracket]:
                    return False
        
        return not stack
