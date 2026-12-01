class Solution:
    def calcOperation(self, stack: List[int], operator: str) -> int:
        rightVal = stack.pop()
        leftVal = stack.pop()

        match operator:
            case "+":
                return leftVal + rightVal
            case "-":
                return leftVal - rightVal
            case "*":
                return leftVal * rightVal
            case "/":
                return int(leftVal / rightVal)

    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+", "-", "*", "/"}
        stack = []

        for char in tokens:
            if char in operators:
                result = self.calcOperation(stack, char)
                stack.append(result)
                continue

            stack.append(int(char))                

        return stack.pop()  