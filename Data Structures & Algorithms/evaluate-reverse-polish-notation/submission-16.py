import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
       
        op  = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv}
        stack = []
        
        for i in range(len(tokens)):
            
            
            if tokens[i] in op:
                a = tokens[i]
                b = stack.pop()
                c = stack.pop()
                stack.append(int(op[a](c,b)))
            else:
                stack.append(int(tokens[i]))

        return stack[-1]

            


        