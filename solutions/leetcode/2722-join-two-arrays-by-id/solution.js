var join = function(arr1, arr2) {
    const rows = new Map();
    for (const row of [...arr1, ...arr2]) {
        rows.set(row.id, {...rows.get(row.id), ...row});
    }
    return Array.from(rows.values()).sort((a,b) => a.id - b.id);
};
