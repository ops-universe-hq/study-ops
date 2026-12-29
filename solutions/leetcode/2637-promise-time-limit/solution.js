var timeLimit = function(fn, t) {
    return async function(...args) {
        let timer;
        const timeout = new Promise((_, reject) => {
            timer = setTimeout(() => reject("Time Limit Exceeded"), t);
        });
        try {
            return await Promise.race([fn.apply(this,args), timeout]);
        } finally {
            clearTimeout(timer);
        }
    };
};
