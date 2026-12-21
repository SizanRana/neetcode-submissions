class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        
        stack = []
        operators = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: int(a/b)
        }

        for i in range(len(tokens)):
            if tokens[i] in operators:
                b = stack.pop()
                a = stack.pop()
                stack.append(operators[tokens[i]](a, b))
            else:
                stack.append(int(tokens[i]))
            
        
        return stack[-1]



        
        
        