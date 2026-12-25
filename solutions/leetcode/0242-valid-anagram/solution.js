/**
 * @param {string} s
 * @param {string} t
 * @return {boolean}
 */
var isAnagram = function(s, t) {
    let result = false;
    if(s.length !== 0 && t.length !== 0 && s.length === t.length){
        let y = s.toLowerCase().split("").sort().join(""),
            z = t.toLowerCase().split("").sort().join("");
        result = (z === y);
    }
    return result;
};
