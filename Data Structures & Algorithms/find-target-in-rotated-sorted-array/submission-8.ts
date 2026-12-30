class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number}
     */
    search(nums: number[], target: number): number {
        let left: number = 0;
        let right: number = nums.length - 1
        let result: number = -1

        while (left <= right) {
            if (nums[left] === target){
                result = left
                break
            } else if (nums[right] === target){
                result = right
                break
            }

            const mid: number = left + Math.floor((right - left) / 2)

            if (nums[mid] === target){
                result = mid
                break
            }

            if (nums[left] <= nums[mid]){
                if (nums[left] < target && target < nums[mid]){
                    right = mid - 1
                } else {
                    left = mid + 1
                }
            } else {
                if (nums[mid] < target && target < nums[right]){
                    left = mid + 1
                } else {
                    right = mid - 1
                }
            }
        }

        return result
    }
}
