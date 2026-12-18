class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operator = []
        operand = []
        for i in range(len(tokens)):
            if tokens[i] in ('+', '-', '*', '/'):
                y = int(operand.pop())
                x = int(operand.pop())

                if tokens[i] == '+':
                    operand.append(x+y)
                elif tokens[i] == '-':
                    operand.append(x-y)
                elif tokens[i] == '*':
                    operand.append(x*y)
                else:
                    operand.append(int(x/y))
            else:
                operand.append(int(tokens[i]))

        return operand.pop()