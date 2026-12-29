Array.prototype.snail = function(rowsCount, colsCount) {
    if (this.length !== rowsCount * colsCount) return [];
    const result = Array.from({length: rowsCount}, () => []);
    for (let i = 0; i < this.length; i++) {
        const col = Math.floor(i / rowsCount);
        const offset = i % rowsCount;
        const row = col % 2 ? rowsCount - 1 - offset : offset;
        result[row].push(this[i]);
    }
    return result;
};
