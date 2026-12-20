class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s: string): boolean {
        if (s.length % 2 !== 0){
            return false
        }

        const stack: string[] = []
        const matches: {[key: string]: string} = {
            "}": "{",
            "]": "[",
            ")": "("
        }

        for (const p of s){
            if (matches[p]){
                if (matches[p] !== stack[stack.length - 1]){
                    return false
                }else{
                    stack.pop()
                }
            }else {
                stack.push(p)
            }
        }

        return stack.length === 0
    }
}
