# You are given an array of strings tokens that represents a valid arithmetic expression in Reverse Polish Notation.Return the integer that represents the evaluation of the expression.The operands may be integers or the results of other operations.The operators include '+', '-', '*', and '/'.Assume that division between integers always truncates toward zero.
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == "+":
                stack.append(stack.pop() + stack.pop())
            elif token == "-":
                b, a = stack.pop(), stack.pop()
                stack.append(a - b)
            elif token == "*":
                stack.append(stack.pop() * stack.pop())
            elif token == "/":
                b, a = stack.pop(), stack.pop()
                stack.append(int(a / b))
            else:
                stack.append(int(token))

        return stack[-1]

# Pattern: Operand Stack Evaluation with Truncation-Toward-Zero Division
# Time: O(n) | Space: O(n)