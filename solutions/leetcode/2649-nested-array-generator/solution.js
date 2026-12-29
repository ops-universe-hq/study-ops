var inorderTraversal = function*(arr) {
    const stack = [arr];
    while (stack.length) {
        const value = stack.pop();
        if (Array.isArray(value)) {
            for (let i = value.length - 1; i >= 0; --i) stack.push(value[i]);
        } else yield value;
    }
};
