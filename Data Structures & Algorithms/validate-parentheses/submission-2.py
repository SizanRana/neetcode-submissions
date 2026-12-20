class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False

        parentheses = collections.deque()

        matches = {
            "}": "{",
            "]": "[",
            ")": "("
        }

        for p in s:

            if p in matches and len(parentheses) > 0 and matches[p] == parentheses[len(parentheses) - 1]:
                parentheses.pop()
            else:
                parentheses.append(p)
        
        return len(parentheses) == 0


        