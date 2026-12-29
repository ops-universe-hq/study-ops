var promiseAll = function(functions) {
    return new Promise((resolve, reject) => {
        let remaining = functions.length;
        const values = new Array(remaining);
        if (!remaining) resolve(values);
        functions.forEach((fn, i) => {
            fn().then(value => {
                values[i] = value;
                if (--remaining === 0) resolve(values);
            }, reject);
        });
    });
};
