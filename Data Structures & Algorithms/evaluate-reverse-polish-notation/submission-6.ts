class Solution {
    /**
     * @param {string[]} tokens
     * @return {number}
     */
    evalRPN(tokens: string[]): number {
        const stack: number[] = []
        const operator: {[key in string]: (a: number, b: number) => number} = {
            "+": (a: number, b: number): number => {return a + b},
            "-": (a: number, b: number): number => {return a - b},
            "*": (a: number, b: number): number => {return a * b},
            "/": (a: number, b: number): number => {return Math.trunc(a / b)}
        }

        for (let i = 0; i < tokens.length; i++) {
            if (operator[tokens[i]]) {
                const b = stack.pop()
                const a = stack.pop()
                stack.push(operator[tokens[i]](a, b))
            }else {
                stack.push(parseInt(tokens[i]))
            }
        }

        return stack[0]
    }
}
