class Solution {
    /**
     * @param {number[][]} matrix
     * @param {number} target
     * @return {boolean}
     */
    searchMatrix(matrix: number[][], target: number): boolean {
        const binarySearch = (arr: number[][] | number[]): boolean => {
            let min: number = 0;
            let max: number = arr.length - 1

            while (min <= max) {
                const mid: number = min + Math.floor((max - min) / 2)
                const value: number | number[] = arr[mid]

                if (Array.isArray(value)) {
                    if (target < value[0]){
                        max = mid - 1
                    } else if (target > value[value.length - 1]){
                        min = mid + 1
                    } else {
                        return binarySearch(value)
                    }
                } else if(target === value){
                    return true
                } else if (target > value){
                    min = mid + 1
                } else {
                    max = mid - 1
                }
            }

            return false
        }

        return binarySearch(matrix)
    }
}
