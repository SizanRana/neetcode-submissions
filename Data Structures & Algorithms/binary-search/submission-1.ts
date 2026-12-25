class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number}
     */
    search(nums: number[], target: number): number {
        let low: number = 0;
        let high: number = nums.length - 1

        while (low <= high){
            const mid: number = low + Math.floor((high - low) / 2)

            if(nums[mid] == target){
                return mid
            } else if (target < nums[mid]){
                high = mid - 1
            } else {
                low = mid + 1
            }
        }
        return -1
    }
}
