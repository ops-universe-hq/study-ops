/**
 * @param {string} s
 * @return {boolean}
 */
var isPalindrome = function(s) {
    let loweredOne  = s.toLowerCase().replace(/[\W_]/g, '');
    let reversedOne = loweredOne.split('').reverse().join('');
    return loweredOne === reversedOne;
};
