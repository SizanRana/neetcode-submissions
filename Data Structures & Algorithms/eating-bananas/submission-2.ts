class Solution {
    /**
     * @param {number[]} piles
     * @param {number} h
     * @return {number}
     */
    minEatingSpeed(piles: number[], h: number): number {
        let left: number = 1
        let right: number = Math.max(...piles)
        let result: number = right

        while (left <= right) {
            const mid: number = left + Math.floor((right - left) / 2)

            let totalTime: number = 0
            for (let i: number = 0; i < piles.length; i++) {
                totalTime += Math.ceil(piles[i] / mid)
            }

            if (totalTime <= h){
                right = mid - 1
                result = mid < result ? mid : result
            } else {
                left = mid + 1
            }
        }

        return result
    }
}
