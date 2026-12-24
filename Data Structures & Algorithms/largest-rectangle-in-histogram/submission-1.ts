class Solution {
    /**
     * @param {number[]} heights
     * @return {number}
     */
    largestRectangleArea(heights: number[]): number {
        let maxNumber: number = 0
        const stack: number[][] = []

        for (let i: number = 0; i < heights.length; i++){
            let start: number = i
            const h: number = heights[i]
            while (stack.length && stack[stack.length - 1][1] > h){
                const popped = stack.pop()
                if(popped){
                    const [index, height] = popped
                    const calculatedvalue: number = height * (i - index)
                    maxNumber = maxNumber > calculatedvalue ? maxNumber : calculatedvalue
                    start = index
                }
            }
            stack.push([start, h])
        }

        for (let i: number = 0; i < stack.length; i++){
            const [index, height] = stack[i]
            const calculatedvalue: number = height * (heights.length - index)
            maxNumber = maxNumber > calculatedvalue ? maxNumber : calculatedvalue
        }

        return maxNumber
    }
}
