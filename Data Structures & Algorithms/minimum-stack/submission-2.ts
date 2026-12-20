class MinStack {
    stack: number[] = [];
    smallest: number[] = [];

    constructor() {
        this.stack = []
        this.smallest = []
    }

    /**
     * @param {number} val
     * @return {void}
     */
    push(val: number): void {
        if (this.smallest.length == 0 || val <= this.smallest[this.smallest.length -1]){
            this.smallest.push(val)
        }
        this.stack.push(val)
    }

    /**
     * @return {void}
     */
    pop(): void {
        if(this.smallest[this.smallest.length - 1] == this.stack[this.stack.length - 1]){
            this.smallest.pop()
        }

        this.stack.pop()
    }

    /**
     * @return {number}
     */
    top(): number {
        return this.stack[this.stack.length - 1] ?? null
    }

    /**
     * @return {number}
     */
    getMin(): number {
        return this.smallest[this.smallest.length - 1] ?? null
    }
}
