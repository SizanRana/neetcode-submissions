class Solution {
    /**
     * @param {number[]} temperatures
     * @return {number[]}
     */
    dailyTemperatures(temperatures: number[]): number[] {
        const stack: number[] = []
        const answer: number[] = []

        for (let i = 0; i < temperatures.length; i++){
            while (stack.length && temperatures[stack[stack.length -1]] < temperatures[i]){
                const value: number = stack.pop()
                answer[value] = i - value
            }

            answer.push(0)
            stack.push(i)
        }

        return answer
    }
}
