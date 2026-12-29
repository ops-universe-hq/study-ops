var addTwoPromises = async function(promise1, promise2) {
    const [x, y] = await Promise.all([promise1, promise2]);
    return x + y;
};
