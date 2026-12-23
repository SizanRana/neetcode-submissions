class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        answer = []

        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                value = stack.pop()
                answer[value] = i - value
            
            answer.append(0)
            stack.append(i)

        return answer
        