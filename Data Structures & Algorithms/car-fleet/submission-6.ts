class Solution {
    /**
     * @param {number} target
     * @param {number[]} position
     * @param {number[]} speed
     * @return {number}
     */
    carFleet(target: number, position: number[], speed: number[]): number {
        let fleet: number = 0
        let slowestTime: number = 0

        const descPosition: number[][] = position.map((p, i) => {
            return [p, speed[i]]
        }).sort((a, b) => b[0] - a[0])

        for (const[p, s] of descPosition){
            const time: number = (target - p) / s

            if(time > slowestTime){
                fleet += 1
                slowestTime = time
            }

        }

        return fleet
    }
}
